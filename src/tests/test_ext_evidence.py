import csv
import unittest
from collections import Counter
from decimal import Decimal

from src.ext_evidence import DERIVED, ENTRY, ETH, SAFE, safe_tree
from src.g3_windows import load_blocks, select, split_days


def read(name):
    with (DERIVED / f"{name}.csv").open() as stream:
        return list(csv.DictReader(stream))


class ExtensionEvidenceTests(unittest.TestCase):
    def test_terminal_value_only(self):
        tree = {(): (b"fr", b"mid", 10, b"call", None, b"call"),
                (b"0",): (b"mid", b"next", 8, b"call", None, b"call"),
                (b"0", b"0"): (b"next", SAFE.encode(), 8, b"suicide", None, b""),
                (b"1",): (b"mid", b"other", 2, b"call", b"error", b"call"),
                (b"1", b"0"): (b"other", SAFE.encode(), 2, b"call", None, b"call"),
                (b"2",): (b"mid", SAFE.encode(), 10, b"call", None, b"delegatecall")}
        hit, = safe_tree(tree, True, b"fr", b"mid", 10)
        self.assertEqual((hit["received_wei"], hit["intermediaries"]), (8, "mid|next"))
        self.assertEqual(safe_tree(tree, False, b"fr", b"mid", 10), [])
        tree[(b"3",)] = (b"mid", SAFE.encode(), 3, b"call", None, b"call")
        with self.assertRaises(ValueError):
            safe_tree(tree, True, b"fr", b"mid", 10)

    def test_safe_receipts_by_path_and_unavailable_blocks(self):
        paths = read("searcher-safe-paths")
        coverage = read("searcher-safe-coverage")
        self.assertEqual(len(paths), len({(r["tx_hash"], r["trace_path"]) for r in paths}))
        totals = Counter()
        for p in paths:
            self.assertEqual(p["destination"], SAFE)
            self.assertEqual(int(p["received_wei"]), Decimal(p["received_eth"])*ETH)
            totals[p["block_number"]] += int(p["received_wei"])
        for row in coverage:
            if row["el_covered"] == "0":
                self.assertEqual((row["received_wei"], row["tx_count"], row["path_count"]), ("", "", ""))
            else:
                self.assertEqual(int(row["received_wei"]), totals[row["block_number"]])
        self.assertEqual(sum(r["el_covered"] == "0" for r in coverage), 19)
        self.assertEqual(sum(int(r["received_wei"]) for r in paths if r["date_utc"] == "2025-10-10"),
                         203458233704411636736)
        self.assertEqual(sum(int(r["received_wei"]) for r in paths
                             if r["date_utc"] == "2026-12-04" and r["block_class"] == "C1"),
                         887166071487922428515)

    def test_l1_transactions_reconcile_to_all_blocks(self):
        txs = read("searcher-l1-txs")
        self.assertEqual(len({t["tx_hash"] for t in txs}), len(txs))
        totals = Counter()
        for t in txs:
            n = int(t["block_number"])
            self.assertTrue(0 <= int(t["tx_index"]) < int(t["block_tx_count"]))
            self.assertLessEqual(int(t["entry_sent_wei"]), int(t["deposit_wei"]))
            for scope in ("broad", "narrow"):
                if int(t[scope+"_l1"]):
                    totals[n, scope, "count"] += 1
                    totals[n, scope, "amount"] += int(t["deposit_wei"])
        days = split_days(load_blocks())
        for rows in days.values():
            for b in rows:
                for scope in ("broad", "narrow"):
                    self.assertEqual(totals[b["block_number"], scope, "amount"], b[scope+"_l1_dep_wei"])
                    self.assertEqual(totals[b["block_number"], scope, "count"], b[scope+"_l1_tx"])
        event = {r["block_number"] for r in select(next(iter(days.values())), "focus")}
        sample = [t for t in txs if t["entry_contract"] == ENTRY and int(t["block_number"]) in event]
        self.assertEqual((len(sample), len(set(t["tx_from"] for t in sample))), (62, 19))
        self.assertEqual(len({t["block_number"] for t in sample}), 20)
        self.assertEqual(len({t["fee_recipient"] for t in sample}), 2)
        self.assertTrue(all(t["deposit_sources"] == ENTRY for t in sample))
