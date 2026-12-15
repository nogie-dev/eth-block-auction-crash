"""Offline G3 supplement tests. A public checkout only needs the committed extracts."""
import unittest
from datetime import datetime, timezone
from decimal import Decimal as D
from fractions import Fraction as F

from src.g3_supplement import minute_closes, protocol_rows, read_sources, reconcile
from src.g3_windows import ETH, SCOPES, load_blocks, match, select, split_days
from src.select_event import SECOND


class SourceTests(unittest.TestCase):
    def test_right_edge_close_not_next_open(self):
        center = datetime.fromtimestamp(3600, timezone.utc)
        bars = [(i*SECOND, (i+1)*SECOND-1, D(i+1)) for i in range(7201)]
        data = list(minute_closes(bars, center, "event"))
        self.assertEqual(len(data), 120)
        self.assertEqual(data[0]["ethusdt_close"], 60)
        self.assertEqual(data[59]["stop_s"], 0)
        self.assertEqual(data[59]["ethusdt_close"], 3600)
        self.assertEqual(data[-1]["ethusdt_close"], 7200)
        for invalid in (bars[1:], bars[:-2], bars[:5] + bars[4:]):
            with self.assertRaises(ValueError):
                list(minute_closes(invalid, center, "event"))

    def test_multiple_l1_tags_never_split_or_double_count(self):
        events = [dict(broad_l1=1, broad_l1_protocols="Aave V3|Spark", deposit_wei=11),
                  dict(broad_l1=1, broad_l1_protocols="Aave V3", deposit_wei=5),
                  dict(broad_l1=1, broad_l1_protocols="Euler", deposit_wei=0)]
        rows = {r["protocol"]: r for r in protocol_rows(events, "day", "event", "broad")}
        self.assertEqual(sum(r["deposit_wei"] for r in rows.values()), 16)
        self.assertEqual(rows["multi"]["deposit_wei"], 11)
        self.assertEqual(rows["Spark"]["inclusive_wei"], 11)
        self.assertEqual(rows["Aave V3"]["inclusive_wei"], 16)
        self.assertEqual(rows["Euler"]["l1_tx"], 1)
        self.assertEqual(rows["Euler"]["positive_tx"], 0)
        self.assertEqual(rows["Sky"]["l1_tx"], 0)
        self.assertTrue(all(r["share_of_l1"] is None for r in protocol_rows([], "day", "control", "broad")))

    def test_daily_grid_and_g1(self):
        rows = read_sources()["price-series"]
        for day in split_days(load_blocks()):
            sample = [r for r in rows if r["date_utc"] == day]
            self.assertEqual([r["start_s"] for r in sample], list(range(-3600, 3600, 60)))
            for r in sample:
                self.assertEqual(r["seconds"], 60)
                self.assertEqual(r["start_s"]+60, r["stop_s"])
                self.assertTrue(0 < r["min_1s_close"] <= r["ethusdt_close"] <= r["max_1s_close"])
        prices = {r["stop_s"]: F(r["ethusdt_close"]) for r in rows if r["window"] == "event"}
        self.assertEqual(prices[0] / prices[-600] - 1, F(-3549, 37442))

    def test_cumulative_deposits_and_protocol_totals(self):
        days = split_days(load_blocks())
        sources = read_sources()
        pair, _ = match(select(next(iter(days.values())), "focus"))
        totals = reconcile(days, pair, sources)
        for day, rows in days.items():
            for scope in SCOPES:
                stats = [r for r in totals if r["date_utc"] == day and r["definition"] == scope]
                self.assertEqual(sum(t["deposit_wei"] for t in stats),
                                 sum(b[scope + "_l1_dep_wei"] for b in select(rows, "focus")))
        for role, block in zip("AB", pair):
            data = [r for r in sources["anatomy-txs"] if r["role"] == role]
            self.assertEqual(len({r["tx_hash"] for r in data}), block["dep_tx_count"])
            self.assertEqual(data, sorted(data, key=lambda r: (-r["deposit_wei"], r["tx_hash"])))
            running = 0
            for i, r in enumerate(data, 1):
                self.assertEqual(r["block_number"], block["block_number"])
                self.assertEqual((r["rank"], r["top_10"]), (i, int(i <= 10)))
                self.assertGreater(r["deposit_wei"], 0)
                self.assertEqual(r["deposit_eth"] * ETH, r["deposit_wei"])
                self.assertRegex(r["tx_hash"], r"^0x[0-9a-f]{64}$")
                running += r["deposit_wei"]
                self.assertEqual(r["cumulative_wei"], running)
                self.assertLess(abs(r["cumulative_share"] - F(running, block["dep_wei"])), F(1, ETH))
                self.assertLess(abs(r["share"] - F(r["deposit_wei"], block["dep_wei"])), F(1, ETH))
            self.assertEqual(data[-1]["cumulative_share"], 1)
