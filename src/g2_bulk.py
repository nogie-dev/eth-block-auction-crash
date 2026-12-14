"""Stream large Xatu Parquet inputs to local disk and record the response bodies."""
import argparse
import hashlib
import json
import subprocess
from collections import Counter, defaultdict
from datetime import date

from src.g2_xatu import (CONTROLS, DAYS, DELIVERED, EVENT, EXECUTION, LOG, RAW, daily_rows,
                         execution_url, partition, utc)

BIDS = "mev_relay_bid_trace"
REFERENCE = date(2025, 10, 10)
FIXTURE = RAW / "regression" / f"{DELIVERED}-{REFERENCE}.parquet"


def bid_path(day):
    return RAW / BIDS / f"{day}.parquet"


def execution_files():
    from src.g2_execution import chunks
    for chunk in sorted(chunks()):
        for table in EXECUTION:
            yield execution_url(table, chunk), RAW / table / f"{chunk}.parquet"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda: f.read(8 * 1024 ** 2), b""):
            digest.update(data)
    return digest.hexdigest()


def verify(path, url):
    rows, _ = daily_rows(path)
    query = f"| `{path.relative_to(RAW)}` | `GET {url}` | "
    result = f" | {rows} | `{sha256(path)}` | HTTP 200, {path.stat().st_size} B,"
    if not any(line.startswith(query) and result in line for line in LOG.read_text().splitlines()):
        raise ValueError(f"{path}: local data and provenance disagree")
    return rows


def collect(url, path):
    if path.exists():
        print("existing", path.name, verify(path, url), flush=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(".parquet.part")
    if part.exists():
        raise FileExistsError(part)
    print(utc(), "GET", url, flush=True)
    proc = subprocess.run(["curl", "-q", "--silent", "--show-error", "--fail", "--max-time", "1800",
                           "--output", str(part), "--write-out", "%{http_code}", url],
                          stdout=subprocess.PIPE, text=True)
    stamp = utc()
    if not part.is_file():
        raise RuntimeError(f"{url}: curl {proc.returncode} HTTP {proc.stdout}, no output")
    size, digest = part.stat().st_size, sha256(part)
    rows, note = "?", "검증 실패"
    try:
        if proc.returncode or proc.stdout != "200":
            raise RuntimeError(f"{url}: curl {proc.returncode} HTTP {proc.stdout}")
        rows, note = daily_rows(part)
        part.rename(path)
    finally:
        name = (part if part.exists() else path).relative_to(RAW)
        with LOG.open("a", encoding="utf-8") as log:
            log.write(f"| `{name}` | `GET {url}` | {stamp} | {rows} | `{digest}` | "
                      f"HTTP {proc.stdout}, {size} B, {note} |\n")
        print(stamp, name, rows, size, digest, note, flush=True)


def audit_files():
    """Verify entire files but inspect execution tables only via Parquet metadata."""
    import pyarrow.parquet as pq
    from src.g2_execution import HEAD_LOG, footer
    heads = json.loads(HEAD_LOG.read_text())
    totals, sizes, files = Counter(), Counter(), Counter()
    schemas = defaultdict(list)
    inputs = [(partition(BIDS, day), bid_path(day)) for day in DAYS]
    inputs += list(execution_files())
    for url, path in inputs:
        table = path.parent.name
        meta = pq.read_metadata(path)
        rows = verify(path, url)
        if rows != sum(meta.row_group(i).num_rows for i in range(meta.num_row_groups)):
            raise ValueError(f"{path}: inconsistent row counts")
        size = path.stat().st_size
        if table in EXECUTION and size != heads[url]["size"]:
            raise ValueError(f"{path}: file size differs from HEAD")
        schema = meta.schema.to_arrow_schema()
        if not any(schema.equals(old) for old in schemas[table]):
            schemas[table].append(schema)
        files[table] += 1
        totals[table] += rows
        sizes[table] += size
        print(table, path.stem, rows, size, len(schema), "fields", flush=True)
    for table, variants in schemas.items():
        print(table, "files", files[table], "rows", totals[table], "bytes", sizes[table],
              "schema variants", len(variants))
        if table == BIDS:
            from src.g2_bids import MATCH_FIELDS
            from src.g2_bid_qa import EXTRA
            for current in variants:
                if any(current.field(k) != variants[0].field(k) for k in MATCH_FIELDS + EXTRA):
                    raise ValueError("bid QA fields changed across input files")
                print("bid schema delta", sorted(set(current.names) ^ set(variants[0].names)))
        if table in EXECUTION:
            sample, = (RAW / "sample" / table).glob("*.footer")
            original = footer(sample).schema.to_arrow_schema()
            for current in variants:
                delta = set(current.names) ^ set(original.names)
                changed = [name for name in current.names if name in original.names
                           and current.field(name) != original.field(name)]
                print(table, "sample schema equal", current.equals(original),
                      "name delta", sorted(delta), "changed", changed)
    print("execution files", sum(files[t] for t in EXECUTION),
          "bytes", sum(sizes[t] for t in EXECUTION))
    print("reference rows", verify(FIXTURE, partition(DELIVERED, REFERENCE)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=["controls", "event", "execution", "reference", "verify"])
    args = parser.parse_args()
    if args.scope == "verify":
        audit_files()
    elif args.scope == "execution":
        for url, path in execution_files():
            collect(url, path)
    elif args.scope == "reference":
        collect(partition(DELIVERED, REFERENCE), FIXTURE)
    else:
        for day in CONTROLS if args.scope == "controls" else (EVENT,):
            collect(partition(BIDS, day), bid_path(day))


if __name__ == "__main__":
    main()
