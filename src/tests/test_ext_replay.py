import csv
import unittest
from collections import Counter
from importlib.util import find_spec

from src.ext_replay import UNION, merge_streams, replay
from src.g3_windows import DERIVED


class ReplayTests(unittest.TestCase):
    def test_lower_rebid_equal_time_and_earliest_copy(self):
        early = (1, 9, "X", "a")
        also = (1, 9, "Y", "b")
        lower = (8, 5, "X", "c")
        events = merge_streams({"A": {early: 1, lower: 3}, "B": {(3, 9, "X", "a"): 2, also: 4}})
        self.assertEqual(len(events), 3)
        self.assertIn(early, events)
        block = dict(slot=1, block_number=7, block_hash="c")
        rows, per_key, stats = replay(block, UNION, events)
        self.assertEqual(rows[1]["max_leader"], "X")
        self.assertEqual((rows[-1]["max_leader"], rows[-1]["latest_leader"]), ("X", "Y"))
        self.assertEqual(stats["lower_updates"], 1)
        self.assertEqual(stats["full_lc_latest"], 1)
        self.assertEqual(sum(t["latest_lead_ms"] for t in per_key), 7)
        self.assertEqual(sum(t["canonical_bids"] for t in per_key), 1)

    @unittest.skipUnless(find_spec("pyarrow"), "PyArrow required to read the compressed bid table")
    def test_archive_and_leader_accounting(self):
        import pyarrow.parquet as pq
        archive = pq.ParquetFile(DERIVED/"auction-bids.parquet")
        with (DERIVED/"auction-builder-metrics.csv").open() as stream:
            stats = {(int(r["block_number"]), r["relay"], r["builder_pubkey"]): r for r in csv.DictReader(stream)}
        with (DERIVED/"auction-summary.csv").open() as stream:
            summary = list(csv.DictReader(stream))
        self.assertEqual(sum(int(r["representative"]) for r in summary), 4)
        self.assertEqual(len(summary), 17)
        copies = {}
        last_block = None
        for n in range(archive.num_row_groups):
            data = archive.read_row_group(n).to_pydict()
            block, relay = data["block_number"][0], data["relay"][0]
            if last_block != block:
                self.assertFalse(copies)
                last_block = block
            self.assertEqual(data["event_index"], list(range(len(data["event_index"]))))
            self.assertEqual(data["timestamp_ms"], sorted(data["timestamp_ms"]))
            for h, pk, v, ms in zip(*(data[k] for k in ("block_hash", "builder_pubkey", "value_wei", "offset_ms"))):
                key = h, pk, v
                if relay == UNION:
                    self.assertEqual(copies.pop(key), ms)
                else:
                    copies[key] = min(ms, copies.get(key, ms))
            for pk, count in Counter(data["builder_pubkey"]).items():
                self.assertEqual(int(stats.pop((block, relay, pk))["bids"]), count)
            self.assertTrue(all(a >= b >= v for a, b, v in zip(data["max_top_wei"], data["latest_top_wei"], data["value_wei"])))
        self.assertFalse(stats)
        self.assertFalse(copies)
