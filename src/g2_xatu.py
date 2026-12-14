"""G2 Xatu input boundaries and recorded downloads. No bid endpoint."""
import argparse
import hashlib
import io
import re
import subprocess
from datetime import datetime, timedelta, timezone
from http.client import parse_headers

from src.probe_sources import LOG, XATU, SourceBlocked, partition, utc

RAW = LOG.parent / "raw" / "xatu"
BEACON = "canonical_beacon_block"
DELIVERED = "mev_relay_proposer_payload_delivered"
EXECUTION = tuple("canonical_execution_" + name for name in ("transaction", "traces", "logs"))
ANCHOR = datetime(2026, 12, 4, 22, 48, 49, tzinfo=timezone.utc)
EVENT = ANCHOR.date()
CONTROLS = tuple(EVENT - timedelta(weeks=n) for n in (4, 3, 2, 1))
DAYS = CONTROLS + (EVENT,)
HEADERS = "https://ethereum-beacon-api.publicnode.com/eth/v1/beacon/headers/"
DAILY = {partition(table, day): RAW / table / f"{day}.parquet"
         for table in (BEACON, DELIVERED) for day in DAYS}


def execution_url(table, chunk):
    if table not in EXECUTION or chunk < 0 or chunk % 1000:
        raise ValueError("expected an execution table and a 1000-block boundary")
    return f"{XATU}{table}/1000/{chunk}.parquet"


def download(url, path, count_rows, bounds=None):
    """Fetch one daily object, finality header or bounded execution sample."""
    args = ["curl", "-q", "-sS", "--max-time", "90", "--suppress-connect-headers", "--include"]
    query = "GET " + url
    if bounds is None:
        if url in DAILY and path == DAILY[url]:
            limit = 8 * 1024**2
        elif (path.parent == RAW / "headers" and path.name == path.stem + ".json"
              and path.stem.isdigit() and url == HEADERS + path.stem):
            limit = 16 * 1024
        else:
            raise ValueError("not an approved G2 file")
    else:
        start, end, length = bounds
        limit = end - start + 1
        if (not any(re.fullmatch(re.escape(XATU + t) + r"/1000/[0-9]+000\.parquet", url)
                    for t in EXECUTION) or not 0 <= start <= end < length or limit > 1024**2):
            raise ValueError("invalid execution range")
        args.extend(["--range", f"{start}-{end}"])
        query += f" Range: bytes={start}-{end}"
    if path.exists():
        raise FileExistsError(path)
    payload = subprocess.check_output(args + ["--max-filesize", str(limit), url])
    stamp = utc()
    response = io.BytesIO(payload)
    status = int(response.readline().split()[1])
    headers = parse_headers(response)
    raw = response.read()
    digest = hashlib.sha256(raw).hexdigest()
    name = path.relative_to(RAW)
    rows, note = "?", "검증 실패"
    try:
        if status != (206 if bounds else 200):
            raise SourceBlocked(f"{url}: HTTP {status}")
        if not 0 < len(raw) <= limit or len(raw) != int(headers.get("Content-Length", len(raw))):
            raise ValueError(f"{url}: length mismatch")
        if bounds and (len(raw) != limit or headers.get("Content-Range") != f"bytes {start}-{end}/{length}"):
            raise ValueError(f"{url}: unexpected response range")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(raw)
        rows, note = count_rows(path)
    finally:
        with LOG.open("a", encoding="utf-8") as log:
            log.write(f"| `{name}` | `{query}` | {stamp} | {rows} | `{digest}` | "
                      f"HTTP {status}, {len(raw)} B, {note} |\n")
        print(stamp, status, name, rows, len(raw), digest, note, flush=True)


def daily_rows(path):
    import pyarrow.parquet as pq
    meta = pq.read_metadata(path)
    if not meta.num_rows:
        raise ValueError(f"{path}: empty day")
    return meta.num_rows, f"{meta.num_columns}열"


def collect(days):
    for day in days:
        for table in (BEACON, DELIVERED):
            url = partition(table, day)
            path = DAILY[url]
            if not path.exists():
                download(url, path, daily_rows)
            else:
                print(path, "local", daily_rows(path))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=["controls", "event"])
    args = parser.parse_args()
    collect(CONTROLS if args.scope == "controls" else (EVENT,))
