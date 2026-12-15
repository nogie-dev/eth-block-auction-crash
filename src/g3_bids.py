"""Q3, E4. A single observed relay. Keep integer wei and original order of exact ties."""
from collections import Counter, defaultdict

from src.g2_bid_qa import wei
from src.g2_bids import batches, matching_parents
from src.g2_coverage import EP, seconds
from src.g3_chain import ratio

RELAY = b"BloXroute Regulated"
EXTRA = ("builder_pubkey", "value", "timestamp_ms")


def lead_changes(events, latest):
    # G0 §7 initializes an empty book at the inclusive left edge, first key wins ties.
    book, leader, changes = {}, None, 0
    for _, price, key, _ in events:
        book[key] = price if latest else max(price, book.get(key, 0))
        next_key = max(book, key=book.get)
        if leader is not None and next_key != leader:
            changes += 1
        leader = next_key
    return changes


def cutoff(events, end):
    missing = dict(n_pk=None, top_wei=None, second_wei=None, gap_wei=None, gap=None,
                   lc_max=None, lc_latest=None)
    if end is None or not events:
        return missing
    highest, recent = {}, []
    for row in events:
        ms, price, key, _ = row
        if ms > end:
            break
        highest[key] = max(price, highest.get(key, 0))
        if ms >= end - 2000:
            recent.append(row)
    prices = sorted(highest.values(), reverse=True)
    top = prices[0] if prices else None
    second = prices[1] if len(prices) > 1 else None
    gap = top - second if second is not None else None
    return dict(n_pk=len(prices), top_wei=top, second_wei=second, gap_wei=gap, gap=ratio(gap, top),
                lc_max=lead_changes(recent, False), lc_latest=lead_changes(recent, True))


def competition(events, block_hash):
    # Stable order (ms, price), as in the G0 reference, retaining file order for ties.
    ordered = sorted(events, key=lambda row: row[:2])
    adopted = {(ms, v) for ms, v, _, h in ordered if h == block_hash}
    if len(adopted) > 1:
        raise ValueError(f"conflicting adopted bid: {block_hash}")
    ms, price = next(iter(adopted), (None, None))
    result = dict(br_observed_bids=len(ordered), br_adopted_offset_ms=ms, br_adopted_wei=price)
    for label, end in (("adopted", ms), ("start", 0)):
        result.update({f"br_{label}_{k}": v for k, v in cutoff(ordered, end).items()})
    return result


def regulated(grid, blocks, parts):
    import pyarrow.compute as pc
    # The first three fields of Q4 (relay, slot and parent) are fixed per dictionary.
    primary = (b.filter(pc.equal(b.column("relay_name"), RELAY)) for b in parts)
    seen = defaultdict(dict)
    counts = Counter()
    for batch, _ in matching_parents(grid, blocks, (p for p in primary if p.num_rows), counts, set()):
        cols = [batch.column(k) for k in ("slot", "block_hash") + EXTRA]
        if any(c.null_count for c in cols):
            raise ValueError("incomplete bid key")
        for s, h, key, raw, ts in zip(*(c.to_pylist() for c in cols)):
            if ts <= 0 or not key:
                raise ValueError(f"{s}: invalid bid timestamp or key")
            seen[s][ts - 1000 * seconds(s), wei(raw), key, h] = None
    result = {s: competition(seen[s], b[EP + "block_hash"]) for s, b in blocks.items()}
    counts["unique"] = sum(len(d) for d in seen.values())
    counts["adopted"] = sum(row["br_adopted_offset_ms"] is not None for row in result.values())
    return result, counts


def evaluate(day, grid, blocks):
    parts = batches(day, EXTRA, grid)
    # Only two historic slots are in scope. The grid between them is for chain checks.
    from src.g2_bulk import REFERENCE
    if day == REFERENCE:
        import pyarrow as pa
        import pyarrow.compute as pc
        selected = pa.array(list(blocks), type=pa.uint32())
        parts = (b.filter(pc.is_in(b.column("slot"), value_set=selected)) for b in parts)
    rows, counts = regulated(grid, blocks, parts)
    print(day, "BloXroute Regulated", dict(counts), flush=True)
    return rows
