"""Independent checks of the published CSV, including on a checkout without raw data."""
import csv
import unittest
from decimal import Decimal

from src.g2_coverage import slots
from src.g3_metrics import COVERAGE, OUTPUT


def fraction(num, den):
    return f"{Decimal(num) / den:.18f}" if den else ""


class PublishedTableTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with OUTPUT.open() as f:
            cls.rows = list(csv.DictReader(f))

    def test_grid_identity_and_coverage(self):
        self.assertEqual(len(self.rows), sum(n for n, _ in COVERAGE.values()))
        for name in ("block_hash", "block_number", "slot"):
            self.assertEqual(len({r[name] for r in self.rows}), len(self.rows))
        for day, (n, hits) in COVERAGE.items():
            rows = [r for r in self.rows if r["date_utc"] == str(day)]
            self.assertEqual(len(rows), n)
            self.assertTrue(all(int(r["slot"]) in slots(day) for r in rows))
            self.assertEqual(sum(bool(r["br_adopted_offset_ms"]) for r in rows), hits)
            numbers = [int(r["block_number"]) for r in rows]
            self.assertEqual(numbers, list(range(numbers[0], numbers[0] + n)))

    def test_flows_and_ratio_eligibility(self):
        for r in self.rows:
            dep, v, ref, net = (int(r[k + "_wei"]) for k in ("dep", "v", "ref", "net"))
            self.assertEqual(dep, int(r["dep_top_wei"]) + int(r["dep_internal_wei"]))
            self.assertEqual(v, dep + int(r["p_wei"]))
            self.assertEqual(ref, int(r["ref_top_wei"]) + int(r["ref_internal_wei"]))
            self.assertEqual(net, v - ref)
            self.assertEqual(int(r["fr_out_wei"]), ref + int(r["pay_wei"] or 0))
            if r["delivered_wei"]:
                self.assertEqual(int(r["recipient_in_wei"]) - int(r["delivered_wei"]),
                                 int(r["recipient_delta_wei"]))
                if r["block_class"] != "C2":
                    self.assertEqual(int(r["onchain_wei"]) - int(r["delivered_wei"]), int(r["delta_wei"]))
            else:
                self.assertEqual(r["block_class"], "C4")
            if r["block_class"] == "C1":
                self.assertNotEqual(r["fee_recipient"], r["proposer_fee_recipient"])
                self.assertEqual(r["delivered_wei"], r["pay_wei"])
                self.assertEqual(r["onchain_wei"], r["pay_wei"])
                self.assertEqual(r["payout_ratio"], fraction(r["pay_wei"], v))
                self.assertEqual(r["payout_net_ratio"], fraction(r["pay_wei"], net))
            else:
                self.assertIn(r["block_class"], ("C2", "C3", "C4"))
                for field in ("pay_wei", "payout_ratio", "payout_net_ratio"):
                    self.assertFalse(r[field])

    def test_tag_shares_and_bid_cutoffs(self):
        for r in self.rows:
            for scope in ("broad", "narrow"):
                for layer in ("l1", "l2", "l2_only"):
                    key = scope + "_" + layer
                    amount = int(r[key + "_dep_wei"])
                    self.assertTrue(0 <= amount <= int(r["dep_wei"]))
                    self.assertEqual(r[key + "_dep_share"], fraction(amount, int(r["dep_wei"])))
                for suffix in ("_tx", "_dep_wei"):
                    self.assertLessEqual(int(r[scope + "_l2_only" + suffix]), int(r[scope + "_l2" + suffix]))
            for mode in ("start", "adopted"):
                key = "br_" + mode + "_"
                observed = (bool(int(r["br_observed_bids"])) if mode == "start"
                            else bool(r["br_adopted_offset_ms"]))
                for field in ("n_pk", "lc_max", "lc_latest"):
                    self.assertEqual(bool(r[key + field]), observed)
                if int(r[key + "n_pk"] or 0) < 2:
                    self.assertFalse(r[key + "gap"])
                else:
                    first = int(r[key + "top_wei"])
                    diff = first - int(r[key + "second_wei"])
                    self.assertEqual(diff, int(r[key + "gap_wei"]))
                    self.assertEqual(r[key + "gap"], fraction(diff, first))
