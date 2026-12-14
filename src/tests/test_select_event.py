"""Created data only. Never open project data or any network resource."""

import csv
import io
import json
import random
import sys
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

from src.select_event import SECOND, main, parse_utc, read_bars, select_event

START = parse_utc("2001-01-01T23:59:59Z")


def synthetic(prices):
    for i, price in enumerate(prices):
        opened = START + i * SECOND
        yield opened, opened + SECOND - 1, Decimal(price)


def run_series(prices, ties="error"):
    return select_event(synthetic(prices), START, START + len(prices) * SECOND, ties)


class SelectorTests(unittest.TestCase):
    def test_csv_zip_midnight_cli(self):
        bars = list(synthetic([100] * 600 + [75]))
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            first = Path(tmp) / "ETHUSDT-1s-2001-01-01.csv"
            second = Path(tmp) / "ETHUSDT-1s-2001-01-02.zip"
            for path, part in ((first, bars[:1]), (second, bars[1:])):
                stream = io.StringIO()
                for t, close, p in part:
                    csv.writer(stream).writerow([t, p, p, p, p, 0, close, 0, 0, 0, 0, 0])
                if path == first:
                    first.write_text(stream.getvalue())
                else:
                    with ZipFile(second, "w") as archive:
                        archive.writestr(second.with_suffix(".csv").name, stream.getvalue())
            output = io.StringIO()
            args = ["select_event", "--start", "2001-01-01T23:59:59Z", "--stop",
                    "2001-01-02T00:10:00Z", "--ties", "error", str(first), str(second)]
            with patch.object(sys, "argv", args), redirect_stdout(output):
                main()
            result = json.loads(output.getvalue())
            self.assertEqual(result["simple_return_exact"], "-1/4")
            self.assertEqual(result["windows"], 1)
            self.assertEqual(result["end_close_utc"], "2001-01-02T00:09:59.999999Z")
            print("Synthetic CLI:", output.getvalue().strip())

    def test_rolling_ratio_not_absolute_drop(self):
        prices = [1000, 100] + [100] * 598 + [900, 50]
        self.assertEqual(run_series(prices)["simple_return_exact"], "-1/2")

    def test_first_window_boundary_is_independent_of_search_stop(self):
        # Two synthetic windows with identical returns. The first wins.
        start = parse_utc("2026-09-15T00:00:00Z")
        bars = ((t, t + SECOND - 1, Decimal(100))
                for t in range(start, start + 602 * SECOND, SECOND))
        result = select_event(bars, start, start + 602 * SECOND, "earliest")
        self.assertEqual(result["minimum_count"], 2)
        self.assertEqual(result["start_close_utc"], "2026-09-15T00:00:00.999999Z")
        self.assertEqual(result["end_close_utc"], "2026-09-15T00:10:00.999999Z")
        self.assertEqual(result["stop_exclusive_utc"], "2026-09-15T00:10:01.000000Z")
        self.assertEqual(result["search_stop_exclusive_utc"], "2026-09-15T00:10:02.000000Z")

    def test_reference_all_offsets(self):
        rng = random.Random(42)
        prices = [rng.randint(1, 10000) for _ in range(2111)]
        changes = [Fraction(prices[i], prices[i - 600]) - 1 for i in range(600, len(prices))]
        result = run_series(prices, "earliest")
        self.assertEqual(result["simple_return_exact"], str(min(changes)))
        self.assertEqual(result["windows"], len(changes))

    def test_precision(self):
        prices = [1] * 600 + ["0.5", "0.499999999999999999999999999999"]
        self.assertEqual(run_series(prices)["end_price"], prices[-1])

    def test_ties_are_explicit(self):
        prices = [100, 200] + [100] * 598 + [50, 100]
        with self.assertRaisesRegex(ValueError, "tied"):
            run_series(prices)
        self.assertEqual(run_series(prices, "earliest")["end_price"], "50")
        result = run_series(prices, "latest")
        self.assertEqual((result["minimum_count"], result["end_price"]), (2, "100"))

    def test_bad_coverage_or_unit(self):
        bars = list(synthetic([10] * 602))
        for bad in (bars[1:], bars[:-1], bars[:22] + bars[23:], bars[:2] + bars[1:],
                    list(reversed(bars)), bars + bars[:1],
                    [(a // 1000, b // 1000, p) for a, b, p in bars],
                    [(a, b + 1, p) for a, b, p in bars]):
            with self.assertRaises(ValueError):
                select_event(bad, START, START + 602 * SECOND, "earliest")
        with self.assertRaises(ValueError):
            run_series([1] * 600)

    def test_bad_close_or_schema(self):
        for price in ("NaN", "Inf", "-1", "0"):
            with self.assertRaises(ValueError):
                run_series([1] * 600 + [price])
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            path = Path(tmp) / "ETHUSDT-1s-2001-01-01.csv"
            path.write_text("1,2,3\n")
            with self.assertRaises(ValueError):
                list(read_bars([path]))
            with self.assertRaises(ValueError):
                list(read_bars([Path(tmp) / "BTCUSDT-1s-2001-01-01.csv"]))
