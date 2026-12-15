import json
import unittest
from collections import Counter
from unittest.mock import patch
from importlib.util import find_spec

from src.g3_execution import TRACE, traces
from src.g3_flows import (ALLOWLIST, LINK, TRANSFER, Accounting, EventRule, Transfer, classify,
                          effective_price, event_tags, reverted, rules)


def block():
    return Accounting(dict(block_number=1, fee_recipient="fr", proposer_fee_recipient="p",
                           gas_used=0, delivered_wei=8))


class FlowTests(unittest.TestCase):
    def test_gas_price_old_new_and_cap_check(self):
        self.assertEqual(effective_price(11, 0, 0, 0, 10), 11)
        self.assertEqual(effective_price((12).to_bytes(16, "little"), 3, 16, 2, 10), 12)
        self.assertEqual(effective_price(11, 2, 11, 5, 10), 11)
        with self.assertRaises(ValueError):
            effective_price(16, 4, 16, 2, 10)
        with self.assertRaises(ValueError):
            effective_price(9, 1, 0, 0, 10)

    def test_reverted_descendants_not_siblings(self):
        failed = {(b"0", b"1")}
        self.assertTrue(reverted((b"0", b"1", b"2"), failed))
        self.assertFalse(reverted((b"0", b"10"), failed))

    def test_payments_are_nested_and_not_assumed_last(self):
        b = block()
        b.priority = 2
        b.transfers = [Transfer(b"a", (), b"x", b"fr", 10), Transfer(b"b", (), b"fr", b"router", 8),
                       Transfer(b"b", (b"1",), b"router", b"p", 8),
                       Transfer(b"c", (b"2",), b"fr", b"refund", 2),
                       Transfer(b"d", (), b"fr", b"fr", 20)]
        r = b.finish()
        self.assertEqual((r["block_class"], r["dep_wei"], r["v_wei"], r["ref_wei"]), ("C1", 10, 12, 2))
        self.assertEqual((r["pay_tx"], r["ref_internal_wei"], r["ref_top_wei"]), ("b", 2, 0))
        self.assertEqual(r["payout_net_ratio"], "0.800000000000000000")

    def test_unrelated_or_split_recipient_inflow_not_pay(self):
        for tx, path in ((b"b", (b"0",)), (b"a", (b"1",))):
            b = block()
            b.transfers = [Transfer(b"a", (b"0",), b"fr", b"router", 8),
                           Transfer(tx, path, b"router", b"p", 8)]
            r = b.finish()
            self.assertEqual((r["block_class"], r["recipient_delta_wei"], r["delta_wei"]), ("C3", 0, -8))
            self.assertIsNone(r["payout_ratio"])
        b = block()
        b.transfers = [Transfer(b"t", (), b"fr", b"p", 5), Transfer(b"z", (), b"other", b"p", 3)]
        self.assertEqual(b.finish()["delta_wei"], -3)
        self.assertIsNone(b.row["pay_wei"])

    def test_missing_delivery_self_recipient_and_duplicate_payment(self):
        self.assertEqual(classify(b"fr", b"", None, [])["block_class"], "C4")
        self.assertEqual(classify(b"fr", b"fr", 8, [])["block_class"], "C2")
        with self.assertRaises(ValueError):
            classify(b"fr", b"p", 8, [Transfer(t, (), b"fr", b"p", 8) for t in (b"a", b"b")])

    def test_signed_net_and_zero_dep(self):
        b = block()
        b.priority = 4
        b.transfers = [Transfer(b"t", (), b"fr", b"p", 8), Transfer(b"u", (), b"fr", b"x", 6)]
        r = b.finish()
        self.assertEqual(r["payout_net_ratio"], "-4.000000000000000000")
        self.assertIsNone(r["broad_l1_dep_share"])
        self.assertEqual(r["dep_wei"], 0)

    @unittest.skipUnless(find_spec("pyarrow"), "locked PyArrow required")
    def test_trace_roots_failed_branch_and_non_transferring_calls(self):
        import pyarrow as pa
        b = block()
        b.transfers = [Transfer(b"t", (), b"x", b"fr", 5)]
        def row(path, src, dst, v, sub=0, error=None, call=b"call", kind=b"call"):
            return (1, 0, b"t", path, kind, call, src, dst, None, v.to_bytes(32, "little"), error, sub)
        rows = [row(None, b"x", b"fr", 5, 4), row(b"0", b"a", b"b", 0, 1, b"Reverted"),
                row(b"0_0", b"b", b"fr", 20), row(b"1", b"c", b"fr", 4, call=b"delegate_call"),
                row(b"2", b"c", b"fr", 5, kind=b"suicide", call=b""),
                row(b"3", b"c", b"fr", 7, error=b"Reverted")]
        cols = [pa.array(col, type=pa.binary(32) if name == "action_value" else None)
                for name, col in zip(TRACE, zip(*rows))]
        batch = pa.record_batch(cols, names=list(TRACE))
        counts = Counter()
        with patch("src.g3_execution.batches", return_value=[batch]):
            traces(0, {1: b}, {b"t": (1, 0, b"x", b"fr", 5, True)}, counts)
        self.assertEqual(b.finish()["dep_wei"], 10)
        self.assertEqual(counts["excluded_descendants"], 1)


class TagTests(unittest.TestCase):
    def test_frozen_scope_including_factories(self):
        mapping = rules()
        data = json.loads(ALLOWLIST.read_text())
        for entry in data["entries"] + data["factory_sets"]:
            addr = entry.get("address") or entry["addresses"][0]
            for event in entry["events"]:
                info = data["events"][event]
                topic = info["topic0"].encode()
                found = event_tags(mapping, addr.upper().encode(), topic, None, None)
                self.assertEqual(found, {s + "_" + info["layer"].lower() for s in entry["sets"]}
                                 if info["layer"] != "A" else set())
                self.assertFalse(event_tags(mapping, b"other", topic, None, None))
                self.assertFalse(event_tags(mapping, addr.encode(), b"other", None, None))

    def test_l1_l2_hash_dedup_and_token_diagnostic(self):
        b = block()
        b.fr = b"0x" + b"f" * 40
        mapping = {(b"a", b"one"): EventRule("aave_v3_liquidation_call", "L1", ("narrow", "broad"), "Aave V3"),
                   (b"b", b"two"): EventRule("comet_buy_collateral", "L2", ("broad",), "Compound III")}
        for _ in range(2):
            b.log(mapping, b"t", b"A", b"one", b"0x" + LINK, None, None, None)
        for tx in (b"t", b"u"):
            b.log(mapping, tx, b"b", b"two", None, None, None, None)
        dst = b"0x" + b"0"*24 + b.fr[2:]
        b.log(mapping, b"u", b"token", TRANSFER, None, dst, None, b"0x" + b"1"*64)
        b.log(mapping, b"u", b"nft", TRANSFER, None, dst, b"id", b"0x")
        b.transfers = [Transfer(b"t", (), b"x", b.fr, 3), Transfer(b"t", (b"0",), b"y", b.fr, 1),
                       Transfer(b"u", (), b"z", b.fr, 4)]
        r = b.finish()
        self.assertEqual(b.protocols[b"t", "broad_l1"], {"Aave V3"})
        self.assertEqual(b.protocols[b"t", "broad_l2"], {"Compound III"})
        self.assertEqual((r["broad_l1_tx"], r["broad_l2_tx"], r["broad_l2_only_tx"]), (1, 2, 1))
        self.assertEqual((r["narrow_l2_tx"], r["narrow_link_tx"], r["token_in_count"]), (0, 1, 1))
        self.assertEqual((r["v_wei"], r["narrow_l1_dep_share"]), (8, "0.500000000000000000"))
