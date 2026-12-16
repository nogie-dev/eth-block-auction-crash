import csv
import unittest
from collections import Counter
from src.ext_outflows import CODES, DERIVED, REFUND, SAFE, allocate, classify, load_blocks


class OutflowTests(unittest.TestCase):
    def test_conservation_and_pay(self):
        def leg(a, b, v, kind=b"call", error=None):
            return a, b, v, kind, error, b"call"
        tree = {(): leg(b"fr", b"m", 19),
                (b"0",): leg(b"m", b"builder-payer", 2),
                (b"1",): leg(b"m", b"p", 7),
                (b"2",): leg(b"m", SAFE.encode(), 10, b"suicide"),
                (b"3",): leg(b"m", b"unknown", 4, error=b"reverted")}
        legs = allocate(tree, {"builder-payer"}, "p", 7)
        self.assertEqual([(k, v) for _, k, v, _ in legs], [("r1", 2), ("pay", 7), ("r3", 10)])
        self.assertEqual(classify("p", set(), "p"), "r4")
        self.assertEqual(classify(REFUND, set(), None), "r2")
        with self.assertRaises(ValueError):
            classify(SAFE, {SAFE}, "p")
        with self.assertRaises(ValueError):
            allocate(tree, set(), "p", 4)

    def test_all_blocks_reconcile(self):
        with (DERIVED/"builder-outflows.csv").open() as stream:
            paths = list(csv.DictReader(stream))
        self.assertEqual(len(paths), len({(r["tx_hash"], r["trace_path"]) for r in paths}))
        totals = Counter()
        for row in paths:
            self.assertIn(row["category"], CODES)
            self.assertEqual(row["method"], "terminal")
            self.assertEqual(bool(row["matched_roles"]), row["category"] == "r1")
            self.assertEqual(row["destination"] == SAFE, row["category"] == "r3")
            totals[int(row["block_number"])] += int(row["amount_wei"])
        for b in load_blocks():
            self.assertEqual(totals.pop(b["block_number"], 0), b["ref_wei"])
        self.assertFalse(totals)
