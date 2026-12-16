import csv
import unittest

from src.ext_auction import DERIVED, RELAY, TARGETS, cases, load_blocks, relay_info, split_days


def read(name):
    with (DERIVED / f"auction-{name}.csv").open() as stream:
        return list(csv.DictReader(stream))


class AuctionTests(unittest.TestCase):
    def test_unobserved_relay_has_no_zero_price_or_time(self):
        row = dict(date_utc="d", block_number=1, slot=1, block_hash="h")
        r = relay_info(row, "relay", [], 0, b"parent")
        self.assertEqual(r["unique_bids"], 0)
        self.assertIsNone(r["first_offset_ms"])
        self.assertIsNone(r["canonical_amount_matches"])
        self.assertIsNone(r["pubkeys"])

    def test_posthoc_parent_matched_counts_and_values(self):
        sample, rules = cases(split_days(load_blocks()))
        summary = read("summary")
        details = read("relay-coverage")
        self.assertEqual([r["block_number"] for r in sample], [int(r["block_number"]) for r in summary])
        self.assertEqual([int(r["block_number"]) for r in summary if r["posthoc"]=="1"], list(TARGETS))
        for row in summary + read("control"):
            n = row["block_number"]
            group = [r for r in details if r["block_number"] == n]
            primary, = [r for r in group if r["relay"] == RELAY.decode()]
            self.assertEqual(primary["unique_bids"], row["br_observed_bids"])
            self.assertEqual(primary["first_canonical_ms"], row["br_adopted_offset_ms"])
            self.assertGreater(int(primary["canonical_amount_matches"]), 0)
            self.assertEqual(row["br_adopted_wei"], row["delivered_wei"])
            self.assertEqual(int(row["canonical_relays"]), sum(int(r["canonical_rows"]) > 0 for r in group))
            self.assertEqual(len(set(r["parent_hash"] for r in group)), 1)
            self.assertEqual(sum(int(r["matched_rows"])-int(r["duplicate_rows"]) for r in group),
                             sum(int(r["unique_bids"]) for r in group))
            for key in filter(None, row["rule_cases"].split("|")):
                self.assertEqual(rules[int(key[-1])-1]["block_number"], int(n))
