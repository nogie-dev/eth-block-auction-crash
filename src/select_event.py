"""Offline ETHUSDT spot selector. Real inputs require G1 freeze and Muse instruction."""

import argparse
import csv
import io
import json
import re
from collections import deque
from contextlib import contextmanager
from datetime import datetime, timezone
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from zipfile import BadZipFile, ZipFile

SECOND = 1_000_000
WINDOW = 600
PRICE = re.compile(r"[0-9]+(?:\.[0-9]+)?")


def parse_utc(value):
    """Parse a whole second boundary in UTC."""
    dt = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return int(dt.timestamp()) * SECOND


def format_utc(micros):
    seconds, sub = divmod(micros, SECOND)
    return datetime.fromtimestamp(seconds, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S") + f".{sub:06d}Z"


@contextmanager
def open_csv(path):
    if path.suffix == ".zip":
        with ZipFile(path) as archive:
            if archive.namelist() != [path.with_suffix(".csv").name]:
                raise ValueError(f"{path}: expected one matching CSV")
            with archive.open(archive.namelist()[0]) as raw:
                with io.TextIOWrapper(raw, encoding="ascii", newline="") as stream:
                    yield stream
    elif path.suffix == ".csv":
        with path.open(encoding="ascii", newline="") as stream:
            yield stream
    else:
        raise ValueError(f"{path}: expected .csv or .zip")


def read_bars(paths):
    for path in paths:
        if not re.fullmatch(r"ETHUSDT-1s-\d{4}-\d{2}-\d{2}\.(zip|csv)", path.name):
            raise ValueError(f"{path}: expected a daily ETHUSDT-1s archive or CSV")
        with open_csv(path) as stream:
            for i, row in enumerate(csv.reader(stream, strict=True), 1):
                if (len(row) != 12 or not row[0].isdigit() or not row[6].isdigit()
                        or not PRICE.fullmatch(row[4])):
                    raise ValueError(f"{path}:{i}: invalid Binance spot kline")
                yield int(row[0]), int(row[6]), Decimal(row[4])


def select_event(bars, start, stop, ties):
    """Require complete [start, stop) bar opens. Rank by exact close/close ratio."""
    if start % SECOND or stop % SECOND or stop - start <= WINDOW * SECOND:
        raise ValueError("need whole-second boundaries and more than 600 bars")
    if ties not in ("earliest", "latest", "error"):
        raise ValueError("unknown tie policy")

    history = deque(maxlen=WINDOW)
    expected = start
    best = None
    for opened, closed, price in bars:
        if opened != expected or opened >= stop or closed != opened + SECOND - 1:
            raise ValueError(f"expected 1s bar at {expected} us, got {opened}..{closed}")
        if not price.is_finite() or price <= 0:
            raise ValueError(f"invalid close at {opened}")
        if len(history) == WINDOW:
            previous = history[0]
            ratio = Fraction(price) / Fraction(previous)
            if best is None or ratio < best:
                best, count = ratio, 1
                end, best_start, best_end = closed, previous, price
            elif ratio == best:
                count += 1
                if ties == "latest":
                    end, best_start, best_end = closed, previous, price
        history.append(price)
        expected += SECOND
    if expected != stop:
        raise ValueError(f"incomplete input: expected data through {stop}, got {expected}")
    if count > 1 and ties == "error":
        raise ValueError(f"{count} tied minima")

    change = best - 1
    return {
        "market": "Binance spot ETHUSDT",
        "first_open_utc": format_utc(start),
        "search_stop_exclusive_utc": format_utc(stop),
        "window_seconds": WINDOW,
        "bars": (stop - start) // SECOND,
        "windows": (stop - start) // SECOND - WINDOW,
        "start_close_utc": format_utc(end - WINDOW * SECOND),
        "end_close_utc": format_utc(end),
        "stop_exclusive_utc": format_utc(end + 1),  # Binance close is inclusive in µs.
        "start_price": str(best_start),
        "end_price": str(best_end),
        "simple_return_exact": str(change),
        "tie_policy": ties,
        "minimum_count": count,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, type=parse_utc, help="first open YYYY-MM-DDTHH:MM:SSZ")
    parser.add_argument("--stop", required=True, type=parse_utc, help="exclusive open YYYY-MM-DDTHH:MM:SSZ")
    parser.add_argument("--ties", required=True, choices=("earliest", "latest", "error"))
    parser.add_argument("paths", nargs="+", type=Path, help="daily spot files in chronological order")
    args = parser.parse_args()
    try:
        event = select_event(read_bars(args.paths), args.start, args.stop, args.ties)
    except (ValueError, OSError, BadZipFile, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(event, sort_keys=True))


if __name__ == "__main__":
    main()
