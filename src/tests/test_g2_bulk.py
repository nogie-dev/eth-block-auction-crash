"""No network and no project data for acquisition tests."""
import hashlib
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import call, patch

from src import g2_bulk as bulk


class BulkTests(unittest.TestCase):
    def test_stages_are_separate(self):
        for name, days in [("controls", bulk.CONTROLS), ("event", (bulk.EVENT,))]:
            with patch("sys.argv", ["g2_bulk", name]), patch.object(bulk, "collect") as fetch:
                bulk.main()
                self.assertEqual(fetch.call_args_list,
                                 [call(bulk.partition(bulk.BIDS, d), bulk.bid_path(d)) for d in days])
        with patch("sys.argv", ["g2_bulk", "reference"]), patch.object(bulk, "collect") as fetch:
            bulk.main()
            fetch.assert_called_once_with(bulk.partition(bulk.DELIVERED, bulk.REFERENCE), bulk.FIXTURE)

    def test_cached_files_must_match_provenance(self):
        def streamed(args, **kwargs):
            Path(args[args.index("--output") + 1]).write_bytes(b"example")
            return CompletedProcess(args, 0, stdout="200")
        with TemporaryDirectory(dir=Path(__file__).parent) as folder:
            raw = Path(folder)
            ledger = raw / "log.md"
            path = raw / "table" / "test.parquet"
            with patch.multiple(bulk, RAW=raw, LOG=ledger), patch("builtins.print"), \
                    patch.object(bulk.subprocess, "run", side_effect=streamed) as run, \
                    patch.object(bulk, "daily_rows", return_value=(42, "test")):
                bulk.collect("https://example.org/file", path)
                bulk.collect("https://example.org/file", path)
                run.assert_called_once()
                self.assertIn(hashlib.sha256(b"example").hexdigest(), ledger.read_text())
                self.assertEqual(len(ledger.read_text().splitlines()), 1)
                path.write_bytes(b"changed")
                with self.assertRaises(ValueError):
                    bulk.collect("https://example.org/file", path)
                run.assert_called_once()
