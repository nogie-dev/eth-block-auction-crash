"""Q3 selection. Only slot, network, time grid and hashes enter the control ranking."""
from collections import Counter, defaultdict

from src.g2_bulk import bid_path
from src.g2_coverage import BEACON, EP, canonical, read, seconds, select_control_relay, slots, text
from src.g2_xatu import CONTROLS

MATCH_FIELDS = ("slot", "slot_start_date_time", "meta_network_name", "relay_name",
                "parent_hash", "block_hash")


def batches(day, extra=(), grid=None):
    """Bound memory and project the needed fields. Never assume row-group order."""
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    f = pq.ParquetFile(bid_path(day))
    if grid is None:
        grid = slots(day)
    idx = f.schema.names.index("slot")
    fields = MATCH_FIELDS + extra
    if not set(fields).issubset(f.schema_arrow.names):
        raise ValueError(f"{day}: missing fields {set(fields) - set(f.schema_arrow.names)}")
    groups = []
    for group in range(f.num_row_groups):
        stat = f.metadata.row_group(group).column(idx).statistics
        if stat is None or not stat.has_min_max or (stat.min < grid.stop and stat.max >= grid.start):
            groups.append(group)
    for batch in f.iter_batches(batch_size=32768, row_groups=groups, columns=list(fields)):
        s = batch.column("slot")
        part = batch.filter(pc.and_(pc.greater_equal(s, grid.start), pc.less(s, grid.stop)))
        if not part.num_rows:
            continue
        yield part


def matching_parents(grid, blocks, parts, counts, relays):
    """Use exact 66-byte hashes. Null lookup entries represent empty slots."""
    import pyarrow as pa
    import pyarrow.compute as pc
    heads = [blocks.get(s, {}) for s in grid]
    expected = pa.array([seconds(s) for s in grid], type=pa.uint32())
    parents = pa.array([b.get(EP + "parent_hash") for b in heads], type=pa.binary(66))
    hashes = pa.array([b.get(EP + "block_hash") for b in heads], type=pa.binary(66))
    for part in parts:
        idx = pc.subtract(part.column("slot"), grid.start)
        times = pc.equal(part.column("slot_start_date_time"), pc.take(expected, idx))
        if (times.null_count or not pc.all(times).as_py()
                or pc.unique(part.column("meta_network_name")).to_pylist() != [b"mainnet"]):
            raise ValueError("wrong network or slot time")
        names = pc.unique(part.column("relay_name")).to_pylist()
        if not all(names):
            raise ValueError("missing relay")
        relays.update(text(name) for name in names)
        parent = pc.take(parents, idx)
        valid = pc.fill_null(pc.equal(part.column("parent_hash"), parent), False)
        same = pc.fill_null(pc.equal(part.column("block_hash"), pc.take(hashes, idx)), False)
        if pc.any(pc.and_(same, pc.invert(valid))).as_py():
            raise ValueError("canonical hash with conflicting parent")
        kept = part.filter(valid)
        counts["raw"] += part.num_rows
        counts["empty"] += parent.null_count
        counts["other_parent"] += part.num_rows - parent.null_count - kept.num_rows
        counts["matched_parent"] += kept.num_rows
        if kept.num_rows:
            yield kept, same.filter(valid)


def match_control(grid, blocks, parts):
    hits, counts, relays = defaultdict(set), Counter(), set()
    for batch, same in matching_parents(grid, blocks, parts, counts, relays):
        # Projecting to a set of slots eliminates all duplicate copies for this metric.
        winners = batch.select(["slot", "relay_name"]).filter(same)
        for s, relay in zip(winners.column("slot").to_pylist(), winners.column("relay_name").to_pylist()):
            hits[text(relay)].add(s)
    return {name: hits[name] for name in relays}, counts


def rank():
    stats = {}
    for day in CONTROLS:
        blocks, _ = canonical(slots(day), read(day, BEACON))
        hits, counts = match_control(slots(day), blocks, batches(day))
        if not hits:
            raise ValueError(f"{day}: no bid rows")
        stats[day] = len(blocks), hits
        print(day, len(blocks), dict(counts), "relay labels", sorted(hits), flush=True)
    winner, counts = select_control_relay(stats)
    total = sum(n for n, _ in stats.values())
    for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        cells = []
        for n, hits in stats.values():
            k = len(hits.get(name, ()))
            cells.append(f"{k}/{n} ({k/n:.2%})")
        print("|", name, "|", " | ".join(cells), "|", f"{count}/{total} ({count/total:.2%})", "|")
    print("Q3 leader", winner, counts[winner], total)


if __name__ == "__main__":
    rank()
