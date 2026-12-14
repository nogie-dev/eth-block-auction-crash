"""Reconcile the local G2 grid, response digests and existing G0 bid sizes offline."""
import csv
import hashlib
import json
import shutil
from collections import Counter

from src.g2_coverage import slots
from src.g2_execution import HEAD_LOG, footer
from src.g2_xatu import (CONTROLS, DAILY, DAYS, EXECUTION, HEADERS,
                         LOG, RAW, daily_rows, execution_url, utc)


def verify_file(path, request, rows, ledger):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    status = 206 if " Range:" in request else 200
    size = path.stat().st_size
    name = path.relative_to(RAW)
    prefix = f"| `{name}` | `{request}` | "
    suffix = f" | {rows} | `{digest}` | HTTP {status}, {size} B,"
    if not any(line.startswith(prefix) and suffix in line for line in ledger):
        raise ValueError(f"missing or mismatched ledger record: {name}")
    return size


def samples(ledger):
    heads = json.loads(HEAD_LOG.read_text())
    sizes = []
    for table in EXECUTION:
        directory = RAW / "sample" / table
        tail, = directory.glob("*.footer")
        url = execution_url(table, int(tail.stem))
        if heads[url]["day"] != str(CONTROLS[0]):
            raise ValueError("unexpected sample date")
        size = heads[url]["size"]
        rg = footer(tail).row_group(0)
        col, = [rg.column(i) for i in range(rg.num_columns) if rg.column(i).path_in_schema == "block_number"]
        start = col.dictionary_page_offset if col.has_dictionary_page else col.data_page_offset
        for path, off, rows in [(tail, size - tail.stat().st_size, "해당 없음"),
                                (tail.with_suffix(".block_number"), start, rg.num_rows)]:
            request = f"GET {url} Range: bytes={off}-{off+path.stat().st_size-1}"
            sizes.append(verify_file(path, request, rows, ledger))
    print("execution HEADs", len(heads), "bytes", sum(h["size"] for h in heads.values()),
          "sample ranges", len(sizes), "bytes", sum(sizes))


def main():
    ledger = LOG.read_text(encoding="utf-8").splitlines()
    daily = Counter()
    for url, path in DAILY.items():
        daily[path.parent.name] += verify_file(path, "GET " + url, daily_rows(path)[0], ledger)
    print("daily files", len(DAILY), "bytes", dict(daily))
    with (RAW / "slots-all.csv").open() as f:
        rows = list(csv.DictReader(f))
    with (RAW / "slots-controls.csv").open() as f:
        controls = list(csv.DictReader(f))
    if controls != [r for r in rows if r["date"] in {str(day) for day in CONTROLS}]:
        raise ValueError("control rows changed")
    sizes = {}
    for day in DAYS:
        grid = [r for r in rows if r["date"] == str(day)]
        if [int(r["slot"]) for r in grid] != list(slots(day)):
            raise ValueError(f"{day}: unexpected slot grid")
        last = max(int(r["slot"]) for r in grid if r["status"] == "canonical")
        verify_file(RAW / "headers" / f"{last}.json", "GET " + HEADERS + str(last), 1, ledger)
        head, = [line for line in ledger if line.startswith(f"| {day} |") and " / " in line]
        sizes[day] = int(head.strip("| ").split(" | ")[-1].split(" / ")[1])
        print(day, grid[0]["start_utc"], grid[-1]["start_utc"], "G0 bid bytes", sizes[day])
    print("grid", len(rows), Counter(r["status"] for r in rows),
          "delivered union", sum(bool(r["matched_relays"]) for r in rows),
          "final headers", len(DAYS))
    samples(ledger)
    print("planned bid bytes controls", sum(sizes[d] for d in CONTROLS), "all", sum(sizes.values()),
          "GB", round(sum(sizes.values())/1e9, 3))
    free = shutil.disk_usage(RAW).free
    print(utc(), "free bytes", free, "GiB", round(free / 1024**3, 2))


if __name__ == "__main__":
    main()
