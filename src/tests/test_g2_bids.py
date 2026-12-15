"""Synthetic Arrow batches with copies, alternative parents and empty slots."""
import unittest
from importlib.util import find_spec
from unittest.mock import patch

from src.g2_bids import MATCH_FIELDS, match_control, rank
from src.g2_coverage import EP, seconds


def h(n):
    return f"0x{n:064x}".encode()


def batch(rows):
    import pyarrow as pa
    columns = list(zip(*rows))
    types = [pa.uint32(), pa.uint32(), pa.binary(), pa.binary(), pa.binary(66), pa.binary(66)]
    return pa.record_batch([pa.array(col, type=t) for col, t in zip(columns, types)],
                           names=list(MATCH_FIELDS))


@unittest.skipUnless(find_spec("pyarrow"), "G2 requires the locked PyArrow environment")
class BidTests(unittest.TestCase):
    grid = range(12, 15)
    blocks = {s: {EP+"block_hash": h(s), EP+"parent_hash": h(s-1)} for s in (12, 14)}
    hit = (12, seconds(12), b"mainnet", b"A", h(11), h(12))

    def test_unique_slots_and_exact_join(self):
        rows = [self.hit, self.hit, (12, seconds(12), b"mainnet", b"B", h(11), h(12)),
                (13, seconds(13), b"mainnet", b"B", h(12), h(13)),
                (14, seconds(14), b"mainnet", b"C", h(11), h(12)),
                (14, seconds(14), b"mainnet", b"B", h(13), h(15))]
        hits, counts = match_control(self.grid, self.blocks, [batch(rows), batch([self.hit])])
        self.assertEqual(hits, {"A": {12}, "B": {12}, "C": set()})
        self.assertEqual(counts, dict(raw=7, empty=1, other_parent=1, matched_parent=5))

    def test_bad_parent_network_or_time(self):
        for pos, value in ((4, h(5)), (2, b"hoodi"), (1, seconds(14))):
            row = list(self.hit)
            row[pos] = value
            with self.assertRaises(ValueError):
                match_control(self.grid, self.blocks, [batch([row])])

    def test_selector_reads_only_controls_and_no_amounts(self):
        from src.g2_xatu import CONTROLS
        self.assertEqual(set(MATCH_FIELDS), {"slot", "slot_start_date_time", "meta_network_name",
                                             "relay_name", "parent_hash", "block_hash"})
        with patch("src.g2_bids.canonical", return_value=(self.blocks, 0)), \
                patch("src.g2_bids.slots", return_value=self.grid), \
                patch("src.g2_bids.batches", return_value=[batch([self.hit])]) as read, \
                patch("builtins.print"):
            rank()
        self.assertEqual([c.args for c in read.call_args_list], [(d,) for d in CONTROLS])

    def test_bid_identity_collection_time_and_units(self):
        import pyarrow as pa
        from src.g2_bid_qa import audit, wei
        raw = (10**18).to_bytes(32, "little")
        self.assertEqual(wei(raw), 10**18)
        self.assertNotEqual(wei(raw[::-1]), 10**18)
        with self.assertRaises(ValueError):
            wei(raw[:-1])
        start = seconds(12) * 1000
        values = [raw, raw, raw, raw, (2 * 10**18).to_bytes(32, "little")]
        b = batch([self.hit] * 5)
        for field, arr in [
            ("builder_pubkey", pa.array([b"k", b"k", b"k", b"q", b"k"])),
            ("value", pa.array(values, type=pa.binary(32))),
            ("timestamp_ms", pa.array([start + n for n in (123, 123, 124, 123, 123)])),
            ("timestamp", pa.array([seconds(12)]*5)),
            ("event_date_time", pa.array([start + n for n in range(5)], type=pa.timestamp("ms", tz="UTC"))),
        ]:
            b = b.append_column(field, arr)
        delivered = [dict(slot=12, relay_name=b"A", block_hash=h(12), value=raw)]
        counts, hits = audit(self.blocks, self.grid, [b, b.slice(0, 1)], delivered)
        self.assertEqual((counts["unique"], counts["duplicates"]), (4, 2))
        self.assertEqual((counts["subsecond"], counts["fetch_differs"]), (6, 6))
        self.assertEqual((counts["wrong_second"], counts["ms_nonpositive"]), (0, 0))
        self.assertEqual((counts["multiple_times"], hits["A"]), (1, 1))
        self.assertEqual((counts["amount_match"], counts["amount_conflict"], counts["big_matches"]), (1, 1, 0))
