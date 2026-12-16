"""Lossless millisecond books from Q4-deduplicated bids, with the two Q3 price conventions."""
from collections import Counter, defaultdict
from decimal import Decimal

from src.g2_coverage import seconds
from src.g3_bids import RELAY

UNION = "cross_relay"


def merge_streams(streams):
    """One earliest observation per (hash, key, wei) in this slot. Ties use file order."""
    first = {}
    for events in streams.values():
        for (ms, price, pk, h), order in events.items():
            key = h, pk, price
            if key not in first or (ms, order) < first[key]:
                first[key] = ms, order
    return {(ms, price, pk, h): order for (h, pk, price), (ms, order) in first.items()}


def replay(block, relay, events):
    """At equal milliseconds and values use the first raw-file occurrence, as in G3."""
    sorted_events = sorted(events, key=lambda e: (e[0], e[1], events[e]))
    states = {"max": {}, "latest": {}}
    leaders, lead_time, changes = {}, Counter(), Counter()
    per_key, reductions, canonical_count = defaultdict(list), Counter(), Counter()
    series = []
    offset = 1000*seconds(block["slot"])
    prev = sorted_events[0][0]
    canonical = block["block_hash"]
    for index, (ms, value, pk, h) in enumerate(sorted_events):
        if pk in states["latest"] and states["latest"][pk] > value:
            reductions[pk] += 1
        states["max"][pk] = max(value, states["max"].get(pk, 0))
        states["latest"][pk] = value
        per_key[pk].append((ms, value))
        canonical_count[pk] += h == canonical
        record = dict(block_number=block["block_number"], slot=block["slot"], relay=relay,
                      event_index=index, timestamp_ms=offset+ms, offset_ms=ms, block_hash=h,
                      builder_pubkey=pk, value_wei=Decimal(value), canonical=h == canonical)
        for mode, book in states.items():
            leader = max(book, key=book.get)
            if mode in leaders:
                lead_time[mode, leaders[mode]] += ms-prev
                changes[mode] += leaders[mode] != leader
            record[mode+"_leader"] = leader
            record[mode+"_top_wei"] = Decimal(book[leader])
            leaders[mode] = leader
        prev = ms
        series.append(record)
    stats = []
    for pk, bids in sorted(per_key.items()):
        peak = max(price for ms, price in bids)
        stats.append(dict(block_number=block["block_number"], slot=block["slot"], relay=relay, builder_pubkey=pk,
                          bids=len(bids), distinct_ms=len({ms for ms, _ in bids}), canonical_bids=canonical_count[pk],
                          first_offset_ms=bids[0][0], last_offset_ms=bids[-1][0], first_wei=bids[0][1],
                          max_wei=peak, first_max_offset_ms=next(ms for ms, price in bids if price == peak),
                          latest_wei=bids[-1][1], lower_updates=reductions[pk],
                          max_lead_ms=lead_time["max", pk], latest_lead_ms=lead_time["latest", pk]))
    metrics = dict(full_lc_max=changes["max"], full_lc_latest=changes["latest"],
                   lower_updates=sum(reductions.values()), end_max_wei=max(states["max"].values()),
                   end_latest_wei=max(states["latest"].values()))
    for mode in states:
        if sum(s[mode+"_lead_ms"] for s in stats) != series[-1]["offset_ms"]-series[0]["offset_ms"]:
            raise ValueError("unreconciled lead duration")
    return series, stats, metrics


class Archive:
    def __init__(self):
        import pyarrow as pa
        import pyarrow.parquet as pq
        self.stats = []
        self.records = Counter()
        self.sink = pa.BufferOutputStream()
        self.schema = pa.schema([
            ("block_number", pa.int64()), ("slot", pa.int64()), ("relay", pa.string()),
            ("event_index", pa.int32()), ("timestamp_ms", pa.int64()), ("offset_ms", pa.int32()),
            ("block_hash", pa.string()), ("builder_pubkey", pa.string()), ("value_wei", pa.decimal128(38)),
            ("canonical", pa.bool_()), ("max_leader", pa.string()), ("max_top_wei", pa.decimal128(38)),
            ("latest_leader", pa.string()), ("latest_top_wei", pa.decimal128(38))])
        self.writer = pq.ParquetWriter(self.sink, self.schema, compression="zstd", compression_level=6)

    def add(self, block, streams, summary, info):
        import pyarrow as pa
        union = merge_streams(streams)
        if len(union) != summary["cross_relay_distinct"]:
            raise ValueError("cross-relay dedup mismatch")
        streams = {**streams, UNION: union}
        details = {r["relay"]: r for r in info}
        for name, events in streams.items():
            if not events:
                continue
            plain = {(ms, price, key.decode(), h.decode()): order for (ms, price, key, h), order in events.items()}
            history, stats, metrics = replay(block, name, plain)
            self.writer.write_table(pa.Table.from_pylist(history, schema=self.schema))
            self.stats.extend(stats)
            self.records["union" if name == UNION else "by_relay"] += len(history)
            if name != UNION:
                if sum(r["bids"] for r in stats) != details[name]["unique_bids"]:
                    raise ValueError("per-key reconciliation")
                details[name].update(metrics)
            else:
                summary.update({"union_"+k: v for k, v in metrics.items()})
            if name == RELAY.decode():
                summary.update({"br_"+k: v for k, v in metrics.items()})
                end = summary["br_adopted_offset_ms"]
                last = next(r for r in reversed(history) if r["offset_ms"] <= end)
                summary["br_adopted_latest_top_wei"] = int(last["latest_top_wei"])
                if int(last["max_top_wei"]) != summary["br_adopted_top_wei"]:
                    raise ValueError("Q3 cutoff mismatch")
        for r in info:
            if not r["unique_bids"]:
                r.update(dict.fromkeys(metrics))

    def finish(self):
        self.writer.close()
        print("auction-bids", dict(self.records), "key rows", len(self.stats))
        return self.sink.getvalue().to_pybytes()
