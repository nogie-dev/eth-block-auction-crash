import unittest
from importlib.util import find_spec

from src.g2_coverage import EP, seconds
from src.g3_bids import RELAY, competition, regulated
from src.g3_chain import delivery_info


class DeliveryTests(unittest.TestCase):
    def test_deliveries_multiple_labels_zero_and_missing(self):
        b = {1: {EP + "block_hash": b"h", EP + "block_number": 7}, 2: {EP + "block_hash": b"i"}}
        r = dict(slot=1, block_hash=b"h", block_number=7, relay_name=b"a", value=(7).to_bytes(32, "little"),
                 proposer_fee_recipient=b"0xCD", builder_pubkey=b"0xEF", meta_network_name=b"mainnet",
                 slot_start_date_time=seconds(1))
        result = delivery_info(b, [r, r, dict(r, relay_name=b"b", builder_pubkey=b"0xAB"),
                                   dict(r, value=bytes(32)), dict(r, block_hash=b"orphan")])
        self.assertEqual(result[1]["delivered_wei"], 7)
        self.assertEqual(result[1]["delivery_pubkeys"], "0xab|0xef")
        self.assertEqual(result[1]["delivery_relays"], "a|b")
        self.assertEqual(result[1]["delivery_zero_keys"], 1)
        self.assertIsNone(result[2]["delivered_wei"])
        for change in (dict(proposer_fee_recipient=b"0xa"), dict(value=(8).to_bytes(32, "little"))):
            with self.assertRaises(ValueError):
                delivery_info(b, [r, dict(r, **change)])


class CompetitionTests(unittest.TestCase):
    def test_boundary_and_price_reduction(self):
        rows = [(-2001, 100, "z", "old"), (-2000, 8, "x", "b"), (-1000, 10, "y", "c"),
                (-2, 4, "y", "d"), (0, 6, "x", "e"), (1, 200, "x", "win")]
        m = competition(rows, "win")
        self.assertEqual(m["br_start_n_pk"], 3)
        self.assertEqual(m["br_start_gap_wei"], 90)
        self.assertEqual(m["br_start_gap"], "0.900000000000000000")
        self.assertEqual((m["br_start_lc_max"], m["br_start_lc_latest"]), (1, 2))
        self.assertEqual(m["br_adopted_offset_ms"], 1)
        self.assertEqual(m["br_adopted_gap_wei"], 100)
        self.assertEqual(m["br_adopted_lc_max"], 1)

    def test_missing_vs_zero_and_incomplete_gap(self):
        m = competition([(1, 0, "a", "b")], "win")
        self.assertIsNone(m["br_adopted_n_pk"])
        self.assertEqual(m["br_start_n_pk"], 0)
        self.assertIsNone(m["br_start_gap"])
        self.assertIsNone(competition([], "win")["br_start_n_pk"])
        self.assertIsNone(competition([(0, 8, "k", "b")], "b")["br_start_gap"])
        self.assertIsNone(competition([(0, 0, "k", "b"), (0, 0, "j", "c")], "b")["br_start_gap"])
        with self.assertRaises(ValueError):
            competition([(1, 1, "a", "b"), (2, 1, "a", "b")], "b")

    def test_equal_ms_price_order_and_first_key_tie(self):
        m = competition([(0, 9, "x", "p"), (0, 7, "y", "q"), (1, 9, "y", "r")], "r")
        self.assertEqual((m["br_adopted_lc_max"], m["br_adopted_gap_wei"]), (2, 0))

    @unittest.skipUnless(find_spec("pyarrow"), "locked PyArrow required")
    def test_primary_only_deduplicate_across_batches_and_exclude_wrong_parent(self):
        import pyarrow as pa
        h = lambda n: f"0x{n:064x}".encode()
        def part(relay=RELAY, parent=h(2), block=h(3), price=4):
            return pa.record_batch(dict(slot=pa.array([9], type=pa.uint32()),
                                        slot_start_date_time=pa.array([seconds(9)], type=pa.uint32()),
                                        meta_network_name=[b"mainnet"], relay_name=[relay],
                                        parent_hash=pa.array([parent], type=pa.binary(66)),
                                        block_hash=pa.array([block], type=pa.binary(66)), builder_pubkey=[b"k"],
                                        value=[price.to_bytes(32, "little")], timestamp_ms=[seconds(9)*1000]))
        blocks = {9: {EP+"block_hash": h(3), EP+"parent_hash": h(2)}}
        result, qa = regulated(range(9, 10), blocks, [part(), part(), part(b"other", price=10),
                                                      part(parent=h(1), block=h(4))])
        self.assertEqual((qa["raw"], qa["unique"], qa["other_parent"]), (3, 1, 1))
        self.assertEqual(result[9]["br_adopted_wei"], 4)
