"""Public G0 checks. No event selection. Only HEAD is allowed on Xatu objects."""

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from functools import partial
from http.client import parse_headers
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zipfile import BadZipFile, ZipFile

from src.pipeline import CATALOG, FIRST, LAST

BINANCE = "https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/"
XATU = "https://data.ethpandaops.io/xatu/mainnet/databases/default/"
SCOUT = "https://eth.blockscout.com/api"
# Public, out-of-period swap. See report for the source.
TX = "0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89"
LOG = Path(__file__).resolve().parents[1] / "data" / "provenance.md"


class SourceBlocked(Exception):
    """Stop further checks of the affected host."""


class NoRedirect(HTTPRedirectHandler):
    # Never allow an implicit redirect to turn a HEAD into a GET.
    def redirect_request(self, *args):
        return None


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def open_urllib(req):
    try:
        return build_opener(NoRedirect()).open(req, timeout=20)
    except HTTPError as error:
        return error


def open_curl(req):
    """Explicit diagnostic client. No local curl config, redirects or retries."""
    timeout = "60" if req.full_url.startswith(SCOUT) else "20"
    args = ["curl", "-q", "-sS", "--max-time", timeout, "--suppress-connect-headers"]
    if req.method == "HEAD":
        args.append("--head")
    else:
        if req.full_url.startswith(XATU):
            raise ValueError("Xatu metadata only")
        args.append("--include")
        if req.method == "POST":
            args.extend(["-H", "Content-Type: application/json", "--data-binary", req.data])
    stream = io.BytesIO(subprocess.check_output(args + [req.full_url]))
    status = stream.readline().split()
    if len(status) < 2 or not status[0].startswith(b"HTTP/"):
        raise ValueError("missing HTTP status")
    stream.status = int(status[1])
    stream.headers = parse_headers(stream)
    return stream


def request(name, url, method, payload=None, inspect=None, client=open_urllib):
    if url.startswith(XATU) and method != "HEAD":
        raise ValueError("Xatu metadata only")
    body = json.dumps(payload, separators=(",", ":")).encode() if payload else None
    headers = {"Content-Type": "application/json"} if body else {}
    req = Request(url, data=body, method=method, headers=headers)
    query = f"{method} {url}" + (" " + body.decode() if body else "")
    print(utc(), query, flush=True)
    with client(req) as response:
        fetched = utc()
        status = response.status
        limits = {k: v for k, v in response.headers.items()
                  if "ratelimit" in k.lower().replace("-", "") or k.lower() == "retry-after"}
        size = response.headers.get("Content-Length")
        print(fetched, query, status, "Content-Length", size, limits, flush=True)
        if method == "HEAD":
            if status == 404:
                return None
            if status != 200:
                raise SourceBlocked(f"HTTP {status}")
            if not size or int(size) <= 0:
                raise ValueError("missing or empty Content-Length")
            return int(size)

        # urllib can stop before reading an error page. curl already has the body.
        if status != 200 and client is open_urllib:
            raise SourceBlocked(f"HTTP {status}")
        raw = response.read()
        digest = hashlib.sha256(raw).hexdigest()
        rows, note = "?", "invalid response"
        try:
            if status != 200:
                raise SourceBlocked(f"HTTP {status}")
            rows, note = inspect(raw)
            print(name, "rows", rows, note, "sha256", digest)
        finally:
            if url.startswith(SCOUT):
                note += f", rate-limit/retry headers={json.dumps(limits, sort_keys=True)}"
            with LOG.open("a", encoding="utf-8") as log:
                log.write(f"| {name} | `{query}` | {fetched} | {rows} | `{digest}` | "
                          f"HTTP {status}, {len(raw)} B, memory only, {note} |\n")
        return raw


def zip_url(day):
    return BINANCE + f"ETHUSDT-1s-{day}.zip"


def partition(table, day):
    return f"{XATU}{table}/{day.year}/{day.month}/{day.day}.parquet"


def checksum(raw):
    parts = raw.decode("ascii").split()
    if len(parts) != 2 or not re.fullmatch("[0-9a-fA-F]{64}", parts[0]):
        raise ValueError("invalid checksum")
    if parts[1].lstrip("*") != zip_url(FIRST).split("/")[-1]:
        raise ValueError("wrong checksum file name")
    return 1, f"expected ZIP SHA-256={parts[0].lower()}"


def klines(raw):
    # Only count and check structure/time. Never read a price into the selector.
    with ZipFile(io.BytesIO(raw)) as archive:
        member, = archive.infolist()
        if member.filename != f"ETHUSDT-1s-{FIRST}.csv":
            raise ValueError("unexpected member")
        start_us = int(datetime(FIRST.year, FIRST.month, FIRST.day, tzinfo=timezone.utc).timestamp()) * 10**6
        count = 0
        with archive.open(member) as stream:
            for row in csv.reader(io.TextIOWrapper(stream, encoding="ascii")):
                opened = start_us + count * 10**6
                if len(row) != 12 or int(row[0]) != opened or int(row[6]) != opened + 999999:
                    raise ValueError(f"invalid structure at row {count + 1}")
                count += 1
        if count != 86400:
            raise ValueError(f"incomplete day: {count} rows")
        return count, (f"CSV bytes={member.file_size}, 12 columns, no header, "
                       f"open/close us={start_us}..{opened + 999999}, continuous 1s")


def binance_sample(fetch=request):
    url = zip_url(FIRST)
    expected = fetch("checksum", url + ".CHECKSUM", "GET", inspect=checksum).split()[0].decode()

    def checked(raw):
        if hashlib.sha256(raw).hexdigest() != expected.lower():
            raise ValueError("sha256 mismatch")
        count, note = klines(raw)
        return count, f"SHA-256 verified, {note}"

    fetch("ETHUSDT-1s", url, "GET", inspect=checked)


def item_fields(items):
    counts = Counter(key for item in items for key in item)
    return ",".join(k if n == len(items) else f"{k}({n}/{len(items)})"
                    for k, n in sorted(counts.items())) or "none"


def receipt(raw):
    response = json.loads(raw)
    obj = response["result"]
    if obj["transactionHash"].lower() != TX or not isinstance(obj["logs"], list):
        raise ValueError("invalid receipt")
    return 1, (f"root={','.join(sorted(response))}, result={','.join(sorted(obj))}, "
               f"logs={len(obj['logs'])}, log fields={item_fields(obj['logs'])}")


def calls(raw):
    obj = json.loads(raw)
    items = obj["items"]
    if not isinstance(items, list):
        raise ValueError("invalid internal calls")
    return len(items), (f"root={','.join(sorted(obj))}, next_page={obj['next_page_params'] is not None}, "
                        f"fields={item_fields(items)}")


def check_receipt(fetch=request):
    fetch("receipt", SCOUT + "/eth-rpc", "POST",
          {"jsonrpc": "2.0", "id": 1, "method": "eth_getTransactionReceipt", "params": [TX]},
          receipt)


def check_calls(fetch=request):
    time.sleep(1)
    fetch("internal", f"{SCOUT}/v2/transactions/{TX}/internal-transactions", "GET", inspect=calls)


def coverage(name, url_for, days, fetch=request):
    sizes = []
    missing = []
    for day in days:
        size = fetch(name, url_for(day), "HEAD")
        if size is None:
            missing.append(str(day))
        else:
            sizes.append(size)
        time.sleep(0.4)
    print(name, "available", len(sizes), "/", len(days), "bytes", sum(sizes), "404", missing)
    if missing:
        raise ValueError("coverage incomplete")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coverage", action="store_true", help="HEAD every date in the G1 draft [start, stop)")
    parser.add_argument("--curl", action="store_true", help="use system curl for this run instead of urllib")
    parser.add_argument("--source", action="append",
                        choices=["binance", "blockscout", "receipt", "internal", "xatu"],
                        help="limit checks to selected sources or Blockscout endpoints (repeatable)")
    args = parser.parse_args()
    fetch = partial(request, client=open_curl if args.curl else open_urllib)
    days = [FIRST + timedelta(days=i) for i in range((LAST - FIRST).days)]
    checks = []
    if not args.source or "binance" in args.source:
        checks.append((BINANCE, "Binance", partial(binance_sample, fetch)))
        if args.coverage:
            checks.append((BINANCE, "Binance HEAD", partial(coverage, "Binance", zip_url, days, fetch)))
    for name, check in [("receipt", check_receipt), ("internal", check_calls)]:
        if not args.source or "blockscout" in args.source or name in args.source:
            checks.append((SCOUT, name, partial(check, fetch)))
    if not args.source or "xatu" in args.source:
        dates = days if args.coverage else [days[0], days[-1]]
        for table in CATALOG:
            checks.append((XATU, table, partial(coverage, table, partial(partition, table), dates, fetch)))
    errors = Counter()
    blocked = set()
    for host, name, check in checks:
        if host in blocked:
            print(utc(), name, "SKIPPED after HTTP error")
            continue
        try:
            check()
        except (SourceBlocked, OSError, ValueError, KeyError, TypeError, BadZipFile, csv.Error,
                subprocess.CalledProcessError) as error:
            if isinstance(error, SourceBlocked):
                blocked.add(host)
            errors[type(error).__name__] += 1
            print(utc(), name, "FAILED", error)
    print("Planned checks", len(checks), "failures", dict(errors))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
