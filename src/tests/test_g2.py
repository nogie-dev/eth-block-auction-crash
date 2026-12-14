"""Synthetic G2 checks. No network or Parquet installation required."""
import json
import unittest
from unittest.mock import Mock, patch

from src.g2_coverage import EP, PAYLOAD, canonical, check_header, deliveries, seconds, select_control_relay, slots
from src.g2_xatu import (ANCHOR, CONTROLS, DAILY, DAYS, EVENT, RAW, download, execution_url,
                         partition)


def block(slot, number):
    root = lambda n: f"0x{n:064x}".encode()
    row = {EP + k: 1 for k in PAYLOAD}
    row.update(slot=slot, block_root=root(number), parent_root=root(number-1), payload_present=None)
    row.update({EP+"block_hash": root(number+10), EP+"parent_hash": root(number+9),
                EP+"block_number": number})
    return row


class G2Tests(unittest.TestCase):
    def test_boundaries(self):
        for day in DAYS:
            grid = slots(day)
            center = int(ANCHOR.timestamp()) - (EVENT-day).days * 86400
            self.assertEqual(len(grid), 600)
            self.assertLess(seconds(grid.start-1), center-3600)
            self.assertGreaterEqual(seconds(grid.start), center-3600)
            self.assertLess(seconds(grid.stop-1), center+3600)
            self.assertGreaterEqual(seconds(grid.stop), center+3600)

    def test_skip_and_critical_failures(self):
        rows = [block(1, 11), block(3, 12), block(4, 13)]
        records, duplicates = canonical(range(2, 4), rows + [rows[1]])
        self.assertEqual((list(records), duplicates), ([3], 1))
        with self.assertRaisesRegex(ValueError, "block_root conflict"):
            canonical(range(2, 4), rows + [block(3, 13)])
        with self.assertRaisesRegex(ValueError, "chain gap"):
            canonical(range(2, 4), [rows[0], rows[2]])
        for field in PAYLOAD:
            bad = dict(rows[1], **{EP + field: None})
            with self.assertRaises(ValueError):
                canonical(range(2, 4), [rows[0], bad, rows[2]])

    def test_relay_slot_count(self):
        b = block(2, 14)
        d = dict(slot=2, block_number=14, block_hash=b[EP+"block_hash"], relay_name=b"A", value=b"1")
        rows = [d, d, dict(d, value=b"2"), dict(d, relay_name=b"B"), dict(d, block_hash=b"bad"),
                dict(d, slot=3), dict(d, slot=6)]
        hits, counts = deliveries(range(2, 4), {2: b}, rows)
        self.assertEqual(hits, {"A": {2}, "B": {2}})
        self.assertEqual(counts, dict(raw=6, duplicates=1, unique=5, unmatched=2, union=1))
        with self.assertRaisesRegex(ValueError, "block number"):
            deliveries(range(2, 4), {2: b}, [d, dict(d, block_number=15)])

    def test_header_requires_final_canonical_match(self):
        b = block(2, 14)
        data = dict(root=b["block_root"].decode(), canonical=True,
                    header={"message": dict(slot="2", parent_root=b["parent_root"].decode())})
        result = dict(finalized=True, execution_optimistic=False, data=data)
        path = Mock()
        path.read_bytes.return_value = json.dumps(result).encode()
        self.assertEqual(check_header(path, b)[0], 1)
        for bad in (dict(result, finalized=False), dict(result, execution_optimistic=True),
                    dict(result, data=dict(data, canonical=False)), dict(result, data=dict(data, root="other"))):
            path.read_bytes.return_value = json.dumps(bad).encode()
            with self.assertRaises(ValueError):
                check_header(path, b)

    def test_controls_only_and_ties(self):
        stats = {day: (2, {"A": {1}, "B": {1}}) for day in CONTROLS}
        with self.assertRaises(ValueError):
            select_control_relay(stats)
        stats[CONTROLS[0]] = (2, {"A": {1}, "B": {1, 2}})
        self.assertEqual(select_control_relay(stats)[0], "B")
        stats[EVENT] = (2, {"A": {1, 2}})
        with self.assertRaises(ValueError):
            select_control_relay(stats)

    def test_no_bids_extra_days_or_unbounded_execution_files(self):
        self.assertEqual(len(DAILY), 10)
        with patch("src.g2_xatu.subprocess.check_output") as run:
            for url in [partition("mev_relay_bid_trace", EVENT),
                        partition("canonical_beacon_block", EVENT.replace(day=1)),
                        execution_url("canonical_execution_logs", 1000)]:
                with self.assertRaises(ValueError):
                    download(url, RAW / "ignored", None)
            with self.assertRaises(ValueError):
                download(partition("mev_relay_bid_trace", EVENT), RAW / "ignored", None, (0, 7, 1000))
            run.assert_not_called()
