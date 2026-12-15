"""Independent checks on the static G3 exports. No raw material or native renderer required."""
import csv
import re
import struct
import unittest
from collections import Counter, defaultdict
from decimal import Decimal as D
from statistics import mean

from src.g3_plot_data import payout_bin
from src.g3_windows import DERIVED, ROOT, load_blocks, split_days


def table(name):
    with (DERIVED / (name + ".csv")).open() as stream:
        return list(csv.DictReader(stream))


class ResultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.days = split_days(load_blocks())
        cls.event = next(iter(cls.days.values()))

    def test_shifted_weekly_reference_and_flips(self):
        rows = table("window-metrics")
        benchmark = table("window-comparison")
        groups = defaultdict(list)
        for r in rows:
            groups[r["period"], r["shift_s"]].append(r)
        base = {(r["period"], r["metric"]): int(r["sign"]) for r in benchmark if r["shift_s"] == "0"}
        self.assertEqual(len(benchmark), len(groups) * (len(rows[0]) - 6))
        for r in benchmark:
            group, key = groups[r["period"], r["shift_s"]], r["metric"]
            self.assertEqual([b["date_utc"] for b in group], list(self.days))
            event, *controls = [D(b[key]) for b in group]
            for v, col in ((event, "event"), (min(controls), "control_min"),
                           (max(controls), "control_max"), (mean(controls), "control_mean"),
                           (event - mean(controls), "difference")):
                self.assertLess(abs(v - D(r[col])), D("2e-18"))
            sign = (event > mean(controls)) - (event < mean(controls))
            self.assertEqual(int(r["sign"]), sign)
            self.assertEqual(int(r["reversed"]), int(sign * base[r["period"], key] < 0))

    def test_plot_totals_and_missingness(self):
        timeline = table("figure-1-timeline")
        self.assertEqual([int(r["start_s"]) for r in timeline], list(range(-3600, 3600, 60)))
        prices = [p for p in table("price-series") if p["window"] == "event"]
        self.assertEqual(len(prices), len(timeline))
        for row, price in zip(timeline, prices):
            self.assertEqual(row["price_status"], "observed")
            for k in ("start_utc", "stop_s", "close_utc", "ethusdt_close", "min_1s_close", "max_1s_close"):
                self.assertEqual(row[k], price[k])
        self.assertEqual(sum(int(r["blocks"]) for r in timeline), len(self.event))
        self.assertEqual(sum(D(r["v_sum_eth"]) * 10**18 for r in timeline), sum(r["v_wei"] for r in self.event))
        for k in ("broad_l1_tx", "narrow_l1_tx"):
            self.assertEqual(sum(int(r[k]) for r in timeline), sum(r[k] for r in self.event))
        bids = table("figure-3-competition")
        self.assertEqual(len(bids), len(self.event))
        for point, block in zip(bids, self.event):
            self.assertEqual(int(point["slot"]), block["slot"])
            for key in point:
                if key.startswith("br_"):
                    self.assertEqual(point[key] == "", block[key] is None)

    def test_partition_by_transaction_tag(self):
        selected = {int(r["block_number"]): r["role"] for r in table("q5-candidates") if r["role"] in ("A", "B")}
        deposits = table("anatomy-txs")
        amounts = Counter()
        for r in table("figure-2-deposits"):
            n = int(r["block_number"])
            self.assertEqual(selected[n], r["role"])
            self.assertGreaterEqual(int(r["deposit_wei"]), 0)
            txs = [t for t in deposits if t["block_number"] == r["block_number"]]
            self.assertEqual(r["block_top_1_share"], txs[0]["share"])
            self.assertEqual(r["block_top_10_share"], txs[9]["cumulative_share"])
            scope = r["definition"]
            parts = defaultdict(list)
            for t in txs:
                label = "l1" if t[scope+"_l1"] == "1" else "l2_only" if t[scope+"_l2"] == "1" else "neither"
                parts[label].append(int(t["deposit_wei"]))
            self.assertEqual(int(r["deposit_tx_count"]), len(parts[r["category"]]))
            self.assertEqual(int(r["deposit_wei"]), sum(parts[r["category"]]))
            amounts[n, r["definition"]] += int(r["deposit_wei"])
        for block in self.event:
            n = block["block_number"]
            if n in selected:
                for label in ("broad", "narrow"):
                    self.assertEqual(amounts[n, label], block["dep_wei"])

    def test_protocol_exports(self):
        transactions = table("focus-l1-txs")
        stats = table("focus-protocols")
        names = {"Aave V3", "Aave V4", "Aave V2", "Compound", "Morpho", "Euler", "Sky", "Spark", "multi"}
        self.assertEqual(len(stats), len(self.days) * 2 * len(names))
        for day in self.days:
            for scope in ("broad", "narrow"):
                group = [r for r in stats if r["date_utc"] == day and r["definition"] == scope]
                self.assertEqual({r["protocol"] for r in group}, names)
                events = [t for t in transactions if t["date_utc"] == day and t[scope+"_l1"] == "1"]
                total = sum(int(t["deposit_wei"]) for t in events)
                self.assertEqual(sum(int(r["deposit_wei"]) for r in group), total)
                self.assertEqual(sum(int(r["l1_tx"]) for r in group), len(events))
                for r in group:
                    name = r["protocol"]
                    field = scope+"_l1_protocols"
                    subset = [t for t in events if t[field] == name or (name == "multi" and "|" in t[field])]
                    self.assertEqual(int(r["l1_tx"]), len(subset))
                    self.assertEqual(int(r["positive_tx"]), sum(int(t["deposit_wei"]) > 0 for t in subset))
                    self.assertEqual(int(r["deposit_wei"]), sum(int(t["deposit_wei"]) for t in subset))
                    if total:
                        self.assertLess(abs(D(r["share_of_l1"]) - D(r["deposit_wei"])/total), D("1e-18"))
                    else:
                        self.assertEqual(r["share_of_l1"], "")
                    if name != "multi":
                        inclusive = [t for t in events if name in t[field].split("|")]
                        self.assertEqual(int(r["inclusive_l1_tx"]), len(inclusive))
                        self.assertEqual(int(r["inclusive_wei"]), sum(int(t["deposit_wei"]) for t in inclusive))

    def test_signed_distribution_and_equal_weights(self):
        self.assertEqual([payout_bin(D(x)) for x in ("-1", "0", "0.1", "0.99", "1", "1.01")],
                         [-1, 0, 1, 9, 9, 10])
        hist = table("figure-4-payout")
        for period in ("focus", "full"):
            for kind in ("gross", "net"):
                rows = [r for r in hist if r["period"] == period and r["denominator"] == kind]
                for day in self.days:
                    subset = [r for r in rows if r["date_utc"] == day]
                    self.assertEqual(sum(int(r["bin_count"]) for r in subset), int(subset[0]["n"]))
                for avg in (r for r in rows if r["sample"] == "weekly_mean"):
                    parts = [r for r in rows if r["sample"] == "control" and r["bin_index"] == avg["bin_index"]]
                    self.assertEqual(len(parts), 4)
                    expected = mean(D(r["bin_count"])/D(r["n"]) for r in parts)
                    self.assertLess(abs(D(avg["share"]) - expected), D("1e-18"))

    def test_report_assets(self):
        report = ROOT / "reports/g3-results.md"
        paths = [report.parent / p for p in re.findall(r"\]\(([^)]+)\)", report.read_text())]
        self.assertTrue(all(p.is_file() for p in paths))
        pngs = [p for p in paths if p.suffix == ".png"]
        self.assertEqual(len(pngs), 4)
        for p in pngs:
            head = p.read_bytes()[:24]
            self.assertEqual(head[:8], b"\x89PNG\r\n\x1a\n")
            self.assertGreaterEqual(min(struct.unpack(">II", head[16:24])), 1000)
