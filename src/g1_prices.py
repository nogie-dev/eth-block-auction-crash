"""Fetch or recheck only the frozen G1 Binance spot inputs. No ranking."""

import argparse
import hashlib
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request

from src.pipeline import FIRST, LAST
from src.probe_sources import LOG, SourceBlocked, open_urllib, utc, zip_url
from src.select_event import SECOND, read_bars

RAW = LOG.parent / "raw" / "binance"
DAY = 86400


def check_day(path, day):
    start = int(datetime.combine(day, datetime.min.time(), timezone.utc).timestamp()) * SECOND
    count = 0
    for opened, closed, price in read_bars([path]):
        expected = start + count * SECOND
        if opened != expected or closed != expected + SECOND - 1 or count >= DAY:
            raise ValueError(f"{path}:{count + 1}: expected {expected}, got {opened}..{closed}")
        if price <= 0:
            raise ValueError(f"{path}:{count + 1}: nonpositive close")
        count += 1
    if count != DAY:
        raise ValueError(f"{path}: expected {DAY} bars, got {count}")
    return count


def expected_hash(raw, filename):
    fields = raw.decode("ascii").split()
    if (len(raw.splitlines()) != 1 or len(fields) != 2 or fields[1] not in (filename, "*" + filename)
            or not re.fullmatch("[0-9a-fA-F]{64}", fields[0])):
        raise ValueError(f"{filename}: invalid CHECKSUM")
    return fields[0].lower()


def load(day, archive, download, expected=None):
    """Validate files on disk and append a ledger row for every new body, even on error."""
    url = zip_url(day) + (".CHECKSUM" if expected is None else "")
    path = RAW / Path(url).name
    fetched = None
    if download and not path.exists():
        with open_urllib(Request(url, method="GET")) as response:
            if response.status != 200:
                raise SourceBlocked(f"{url}: HTTP {response.status}")
            raw = response.read()
            fetched = utc()
    else:
        raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    count, note = "?", "검증 실패"
    try:
        if fetched:
            with path.open("xb") as out:
                out.write(raw)
        if expected is None:
            result = expected_hash(raw, archive.name)
            count, note = 1, "ZIP 파일명 확인"
        else:
            if digest != expected:
                raise ValueError(f"{path}: SHA-256 mismatch")
            count = check_day(path, day)
            note = "SHA-256 일치, 결측·중복·역순 각 0"
            result = digest
        return result, len(raw)
    finally:
        if fetched:
            with LOG.open("a", encoding="utf-8") as log:
                log.write(f"| {path.name} | `GET {url}` | {fetched} | {count} | `{digest}` | "
                          f"HTTP 200, {len(raw)} B, {note} |\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="download missing files only")
    args = parser.parse_args()
    if args.download:
        RAW.mkdir(parents=True, exist_ok=True)
    manifest = hashlib.sha256()
    zip_bytes = check_bytes = 0
    days = (LAST - FIRST).days
    for index in range(days):
        day = FIRST + timedelta(days=index)
        path = RAW / Path(zip_url(day)).name
        expected, size = load(day, path, args.download)
        check_bytes += size
        digest, size = load(day, path, args.download, expected)
        zip_bytes += size
        manifest.update(f"{digest}  {path.name}\n".encode("ascii"))
        print(utc(), index + 1, day, "OK", DAY, size, digest, flush=True)
    print("verified days", days, "rows", days * DAY, "missing/duplicates/out-of-order", 0, 0, 0)
    print("zip bytes", zip_bytes, "checksum bytes", check_bytes, "manifest SHA-256", manifest.hexdigest())


if __name__ == "__main__":
    main()
