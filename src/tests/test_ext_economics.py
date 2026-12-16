import csv
import unittest
from fractions import Fraction as F
from statistics import median

from src.ext_economics import CODES, DERIVED, METHODS
from src.g3_windows import load_blocks, select, split_days


def read(name):
    with (DERIVED/(name+".csv")).open() as stream:
        return [{k: int(v) if v.lstrip("-").isdigit() else v for k, v in r.items()}
                for r in csv.DictReader(stream)]


class EconomicsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read("builder-economics")
        cls.days = split_days(cls.rows)

    def test_c1_only_and_flows(self):
        frozen = load_blocks()
        self.assertEqual(len(self.rows), len(frozen))
        for b, r in zip(frozen, self.rows):
            self.assertEqual(b["block_hash"], r["block_hash"])
            self.assertEqual(sum(r[k+"_wei"] for k in CODES), b["ref_wei"])
            self.assertEqual(b["ref_wei"] + (b["pay_wei"] or 0), r["fr_out_wei"])
            self.assertEqual(r["adjusted_wei"], r["v_wei"]-r["r1_wei"])
            if b["block_class"] != "C1":
                self.assertEqual((r["adjusted_ratio"], r["after_pay_ref_wei"]), ("", ""))
            self.assertEqual(r["u2_dep_wei"], b["dep_wei"])
            self.assertEqual(bool(r["u2_hhi"]), b["dep_wei"] > 0)

    def test_sensitivity_totals_and_signed_denominators(self):
        for r in read("payout-sensitivity"):
            group = [b for b in select(self.days[r["date_utc"]], r["period"], r["shift_s"])
                     if b["block_class"] == "C1" and r["fee_recipient"] in ("ALL", b["fee_recipient"])]
            denominators = [b["v_wei"] - sum(b[k+"_wei"] for k in METHODS[r["method"]]) for b in group]
            self.assertEqual(sum(denominators), r["denominator_wei"])
            self.assertEqual(len(group), r["c1"])
            self.assertEqual(sum(d < 0 for d in denominators), r["negative"])
            actual = sum(b["pay_wei"] for b in group)
            self.assertEqual(actual, r["pay_wei"])
            if sum(denominators):
                self.assertLess(abs(F(r["ratio"]) - F(actual, sum(denominators))), F(1, 10**18))
            ratios = [F(b["pay_wei"], d) for b, d in zip(group, denominators) if d]
            if ratios:
                self.assertLess(abs(F(r["median_ratio"]) - median(ratios)), F(1, 10**18))

    def test_rank_sample_and_values(self):
        focus = select(next(iter(self.days.values())), "focus")
        for t in read("builder-correlations"):
            paired = [b for b in focus if b[t["x"]] != "" and b[t["y"]] != ""]
            self.assertEqual(t["c1_pairs"], len(paired))
            self.assertTrue(-1 <= F(t["spearman"]) <= 1)
        for r in read("value-distribution"):
            self.assertTrue(r["v_min_wei"] <= F(r["v_median_wei"]) <= r["v_p95_wei"] <= r["v_max_wei"])
            self.assertEqual(r["dep_wei"]+r["p_wei"], r["v_sum_wei"])
