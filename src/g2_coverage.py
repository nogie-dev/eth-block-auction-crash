"""G2 slot grid, chain checks and control-only delivered coverage. Offline by default."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone

from src.g2_xatu import ANCHOR, BEACON, CONTROLS, DAILY, DAYS, DELIVERED, HEADERS, RAW, download, partition

GENESIS = 1606824023
STEP = 12
EP = "execution_payload_"
PAYLOAD = ("block_hash", "block_number", "parent_hash", "fee_recipient", "base_fee_per_gas",
           "gas_limit", "gas_used", "transactions_count")
COMMON = ("slot", "slot_start_date_time", "meta_network_name")
BLOCK = COMMON + ("block_root", "parent_root", "block_version", "payload_present") + tuple(
    EP + k for k in PAYLOAD)
DELIVERY = COMMON + ("relay_name", "block_number", "block_hash", "value")


def seconds(slot):
    return GENESIS + STEP * slot


def slots(day):
    center = int(datetime.combine(day, ANCHOR.timetz()).timestamp())
    return range(*((center + shift - GENESIS + STEP - 1) // STEP for shift in (-3600, 3600)))


def text(value):
    return value.decode("ascii") if isinstance(value, bytes) else value


def read(day, table):
    import pyarrow.parquet as pq
    fields = BLOCK if table == BEACON else DELIVERY
    file = pq.ParquetFile(DAILY[partition(table, day)])
    if not set(fields).issubset(file.schema_arrow.names):
        raise ValueError(f"{day}: missing {set(fields) - set(file.schema_arrow.names)}")
    for batch in file.iter_batches(columns=list(fields), batch_size=4096):
        for row in batch.to_pylist():
            if (text(row["meta_network_name"]) != "mainnet"
                    or seconds(row["slot"]) != row["slot_start_date_time"]):
                raise ValueError(f"{day}: invalid network or time for {row['slot']}")
            yield row


def canonical(grid, records):
    """Check the two bracketing parents as well, to distinguish skips from missing data."""
    grouped = defaultdict(list)
    for row in records:
        grouped[row["slot"]].append(row)
    before = max(s for s in grouped if s < grid.start)
    after = min(s for s in grouped if s >= grid.stop)
    chain = {}
    duplicates = 0
    for s in [before, *grid, after]:
        if s not in grouped:
            continue
        first, *rest = grouped[s]
        if any(r["block_root"] != first["block_root"] for r in rest):
            raise ValueError(f"block_root conflict: {s}")
        if any(r != first for r in rest):
            raise ValueError(f"inconsistent payload at {s}")
        if s in grid:
            duplicates += len(rest)
        for field in ("block_root", "parent_root", EP + "block_hash", EP + "parent_hash"):
            h = text(first[field]) or ""
            if not re.fullmatch(r"0x[0-9a-fA-F]{64}", h) or not int(h, 16):
                raise ValueError(f"{s}: missing or invalid {field}")
        if first["payload_present"] is False or any(first[EP + k] in (None, b"", "") for k in PAYLOAD):
            raise ValueError(f"{s}: incomplete execution payload")
        chain[s] = first
    rows = list(chain.values())
    for left, right in zip(rows, rows[1:]):
        if (left["block_root"] != right["parent_root"]
                or left[EP + "block_hash"] != right[EP + "parent_hash"]
                or left[EP + "block_number"] + 1 != right[EP + "block_number"]):
            raise ValueError(f"chain gap before {right['slot']}")
    return {s: chain[s] for s in grid if s in chain}, duplicates


def deliveries(grid, blocks, records):
    keys, matched = set(), defaultdict(set)
    counts = Counter()
    for row in records:
        s = row["slot"]
        if s not in grid:
            continue
        counts["raw"] += 1
        name = text(row["relay_name"])
        same_hash = s in blocks and row["block_hash"] == blocks[s][EP + "block_hash"]
        if same_hash and row["block_number"] != blocks[s][EP + "block_number"]:
            raise ValueError(f"{s}: delivered block number mismatch")
        key = (name, s, row["block_hash"], row["value"])
        if key in keys:
            counts["duplicates"] += 1
            continue
        keys.add(key)
        matched.setdefault(name, set())
        if not same_hash:
            counts["unmatched"] += 1
            continue
        matched[name].add(s)
    counts["unique"] = len(keys)
    counts["union"] = len(set().union(*matched.values()))
    return matched, counts


def select_control_relay(stats):
    if set(stats) != set(CONTROLS):
        raise ValueError("only the four control days may be ranked")
    counts = Counter()
    for _, matches in stats.values():
        counts.update({name: len(indices) for name, indices in matches.items()})
    if not counts or not max(counts.values()) or list(counts.values()).count(max(counts.values())) != 1:
        raise ValueError("no unique leading relay")
    return counts.most_common(1)[0][0], counts


def check_header(path, row):
    header = json.loads(path.read_bytes())
    data = header["data"]
    msg = data["header"]["message"]
    if (header["finalized"] is not True or header["execution_optimistic"] is not False
            or data["canonical"] is not True or data["root"] != text(row["block_root"])
            or int(msg["slot"]) != row["slot"] or msg["parent_root"] != text(row["parent_root"])):
        raise ValueError(f"unconfirmed header at {row['slot']}")
    return 1, "finalized, canonical, root 일치"


def grid_report(day, output, fetch_headers):
    grid = slots(day)
    blocks, dup = canonical(grid, read(day, BEACON))
    matches, counts = deliveries(grid, blocks, read(day, DELIVERED))
    last = blocks[max(blocks)]
    path = RAW / "headers" / f"{last['slot']}.json"
    if fetch_headers and not path.exists():
        download(HEADERS + str(last["slot"]), path, lambda p: check_header(p, last))
    if not path.exists():
        raise FileNotFoundError(f"{path}: use --fetch-headers for the finality check")
    final = check_header(path, last)[1]
    print(day, grid, "canonical", len(blocks), "duplicates", dup,
          "root conflicts, missing payloads, chain gaps", 0, 0, 0,
          "empty", [s for s in grid if s not in blocks])
    print("EL", blocks[min(blocks)][EP+"block_number"], last[EP+"block_number"],
          "transactions", sum(b[EP+"transactions_count"] for b in blocks.values()),
          "versions/flags", Counter((text(b["block_version"]), b["payload_present"]) for b in blocks.values()),
          "last", last["slot"], text(last["block_root"]), final)
    print("delivery", dict(counts))
    for s in grid:
        row = blocks.get(s, {})
        output.writerow([day, s, datetime.fromtimestamp(seconds(s), timezone.utc).isoformat(),
                         "canonical" if row else "empty", text(row.get("block_root")),
                         row.get(EP+"block_number"), text(row.get(EP+"block_hash")),
                         ",".join(sorted(n for n in matches if s in matches[n]))])
    return len(blocks), matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    parser.add_argument("--fetch-headers", action="store_true", help="query the last canonical header per window")
    args = parser.parse_args()
    name = "controls" if args.controls_only else "all"
    with (RAW / f"slots-{name}.csv").open("w", encoding="utf-8", newline="") as f:
        output = csv.writer(f)
        output.writerow(["date", "slot", "start_utc", "status", "block_root", "block_number",
                         "block_hash", "matched_relays"])
        stats = {day: grid_report(day, output, args.fetch_headers) for day in CONTROLS}
        winner, counts = select_control_relay(stats)
        denom = sum(n for n, _ in stats.values())
        for relay, count in counts.most_common():
            print(relay, *(f"{len(m.get(relay, ()))}/{n} ({len(m.get(relay, ()))/n:.2%})"
                           for n, m in stats.values()), f"{count}/{denom} ({count/denom:.2%})")
        print("G2 delivered leader", winner)
        if not args.controls_only:
            grid_report(DAYS[-1], output, args.fetch_headers)


if __name__ == "__main__":
    main()
