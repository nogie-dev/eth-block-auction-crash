import csv
import unittest
from collections import defaultdict
from fractions import Fraction as F

from src.ext_market import DERIVED, concentration, key_strata, partner_metrics


def read(name):
    with (DERIVED / f"{name}.csv").open() as stream:
        return list(csv.DictReader(stream))


class MarketTests(unittest.TestCase):
    def test_concentration_including_zero(self):
        self.assertEqual(concentration([1, 0])["gini"], F(1, 2))
        self.assertEqual(concentration([4, 4])["hhi"], F(1, 2))
        for x in ([], [0, 0]):
            self.assertTrue(all(v is None for v in concentration(x).values()))
        ties = partner_metrics([dict(fr=k, deposit_wei=1) for k in ("b", "a")], "fr")
        self.assertEqual(ties["largest_counterparties"], "a|b")
        self.assertEqual(ties["top1_deposit_share"], F(1, 2))

    def test_multi_key_is_one_row(self):
        tags = key_strata([dict(delivery_pubkeys="a|b", deposit_wei=7), dict(delivery_pubkeys="", deposit_wei=5)])
        self.assertEqual(tags["multiple_key_wei"], 7)
        self.assertEqual(tags["none_key_tx"], 1)
        self.assertEqual(tags["single_key_tx"], 0)

    def test_edges_reconcile_to_both_sides(self):
        keys = ("date_utc", "period", "definition")
        edges = read("searcher-builder-matrix")
        for edge in edges:
            for suffix, key in (("tx", "l1_tx"), ("wei", "deposit_wei")):
                self.assertEqual(int(edge[key]), sum(int(edge[group+"_key_"+suffix])
                                                     for group in ("single", "multiple", "none")))
        for name, dims in [("searcher-concentration", keys),
                           ("searcher-contract-metrics", keys+("entry_contract",)),
                           ("searcher-builder-relationships", keys+("entry_contract",)),
                           ("builder-dependency", keys+("fee_recipient",))]:
            grouped = defaultdict(list)
            for row in edges:
                grouped[tuple(row[k] for k in dims)].append(row)
            for row in read(name):
                group = grouped.pop(tuple(row[k] for k in dims), [])
                for field in ("deposit_wei", "entry_sent_wei", "l1_tx", "positive_tx"):
                    self.assertEqual(sum(int(x[field]) for x in group), int(row[field]))
            self.assertFalse(grouped)
        self.assertEqual({r["operator"] for r in read("searcher-labels")}, {"Unknown"})
