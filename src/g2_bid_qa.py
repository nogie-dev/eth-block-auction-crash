"""Window-limited Q3/Q4 bid QA. Raw canonical-parent rows precede exact deduplication."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from src.g2_bids import batches, matching_parents
from src.g2_coverage import BEACON, DELIVERED, EP, canonical, read, seconds, slots, text
from src.g2_bulk import FIXTURE
from src.g2_xatu import DAYS

EXTRA = ("builder_pubkey", "value", "timestamp_ms", "timestamp", "event_date_time")
KEY = ("relay_name", "slot", "parent_hash", "block_hash", "builder_pubkey", "value", "timestamp_ms")
WEI = 10**18
PRIOR = Path(__file__).resolve().parents[1] / "prior-2025-1010"


def wei(value):
    if not isinstance(value, bytes) or len(value) != 32:
        raise ValueError("expected 32-byte UInt256")
    return int.from_bytes(value, "little")


def count_times(batch, counts):
    import pyarrow.compute as pc
    ts = batch.column("timestamp_ms")
    sec = batch.column("timestamp")
    fetched = batch.column("event_date_time")
    if fetched.type.unit != "ms" or any(col.null_count for col in (ts, sec, fetched)):
        raise ValueError("missing timestamp or unexpected precision")
    counts["ms_nonpositive"] += pc.sum(pc.less_equal(ts, 0)).as_py()
    counts["wrong_second"] += pc.sum(pc.not_equal(pc.divide(ts, 1000), sec)).as_py()
    counts["subsecond"] += pc.sum(pc.not_equal(pc.multiply(pc.divide(ts, 1000), 1000), ts)).as_py()
    counts["fetch_differs"] += pc.sum(pc.not_equal(fetched.cast("int64"), ts)).as_py()


def unique_keys(batch):
    import pyarrow as pa
    selected = batch.select(list(KEY))
    if any(col.null_count for col in selected.columns):
        raise ValueError("null bid key")
    unique = pa.Table.from_batches([selected]).group_by(list(KEY), use_threads=False).aggregate([])
    return zip(*(unique.column(k).to_pylist() for k in KEY))


def audit(blocks, grid, parts, deliveries):
    amounts = defaultdict(set)
    for d in deliveries:
        s = d["slot"]
        if s in blocks and d["block_hash"] == blocks[s][EP + "block_hash"]:
            amounts[text(d["relay_name"]), s].add(wei(d["value"]))
    seen, relays = set(), set()
    counts, times = Counter(), defaultdict(set)
    matched, mismatched, big_matches = set(), set(), set()
    for batch, _ in matching_parents(grid, blocks, parts, counts, relays):
        count_times(batch, counts)
        for key in unique_keys(batch):
            if key in seen:
                continue
            seen.add(key)
            name, slot, _, block_hash, _, raw, ts = key
            value = wei(raw)
            if block_hash != blocks[slot][EP + "block_hash"]:
                continue
            pair = text(name), slot
            times[pair].add(ts - 1000 * seconds(slot))
            if pair in amounts:
                if int.from_bytes(raw, "big") in amounts[pair]:
                    big_matches.add(pair)
                if value in amounts[pair]:
                    matched.add(pair)
                else:
                    mismatched.add(pair)
    counts["unique"] = len(seen)
    counts["duplicates"] = counts["matched_parent"] - len(seen)
    counts["canonical_pairs"] = len(times)
    counts["multiple_times"] = sum(len(values) > 1 for values in times.values())
    counts["delivery_overlap"] = len(set(times) & set(amounts))
    counts["amount_match"] = len(matched)
    counts["amount_conflict"] = len(mismatched)
    counts["big_matches"] = len(big_matches)
    return counts, Counter(name for name, _ in times)


def reference():
    """Use an actual UInt256 and the exact G0 wei fixture, independently of float CSV prices."""
    import pyarrow.parquet as pq
    slot = 12775605
    with (PRIOR / "blocks.csv").open() as f:
        anchor, = [r["hash"] for r in csv.DictReader(f) if int(r["slot"]) == slot]
    values = set()
    relays = set()
    for batch in pq.ParquetFile(FIXTURE).iter_batches(columns=["slot", "block_hash", "relay_name", "value"]):
        for d in batch.to_pylist():
            if d["slot"] == slot and text(d["block_hash"]) == anchor and wei(d["value"]) > 0:
                values.add(d["value"])
                relays.add(text(d["relay_name"]))
    raw, = values
    expected = Decimal("411.531438495693134164")
    if wei(raw) != expected * WEI or int.from_bytes(raw, "big") == expected * WEI:
        raise ValueError("G0 delivery wei regression")
    print("G0 delivery", slot, anchor, sorted(relays), raw.hex(), wei(raw), Decimal(wei(raw)) / WEI)
    with (PRIOR / "flashbots-12775605.csv").open() as f:
        bids = list(csv.DictReader(f))
    keys = {r["builder_pubkey"] for r in bids}
    times = [int(r["slot_offset_ms"]) for r in bids if r["block_hash"] == anchor]
    if (len(bids), len(keys), times) != (220, 12, [916]):
        raise ValueError("G0 Flashbots CSV regression")
    print("G0 CSV bids, pubkeys, canonical offset ms", len(bids), len(keys), times)


def main():
    reference()
    total = Counter()
    for day in DAYS:
        grid = slots(day)
        blocks, _ = canonical(grid, read(day, BEACON))
        counts, hits = audit(blocks, grid, batches(day, EXTRA), read(day, DELIVERED))
        print(day, dict(counts), "canonical slots per relay", dict(hits), flush=True)
        total.update(counts)
    print("all", dict(total))


if __name__ == "__main__":
    main()
