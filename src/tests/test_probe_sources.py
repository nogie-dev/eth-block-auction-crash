"""In-memory responses only, including the source availability checks."""

import hashlib
import io
import json
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZIP_DEFLATED, ZipFile

from src import probe_sources as probe


class Response(io.BytesIO):
    def __init__(self, body, status=200):
        super().__init__(body)
        self.status = status
        self.headers = {"Content-Length": str(len(body))}


class ProbeTests(unittest.TestCase):
    def test_xatu_metadata_only(self):
        for table in probe.CATALOG:
            url = probe.partition(table, probe.FIRST)
            with self.assertRaises(ValueError):
                probe.request(table, url, "GET")
            with patch.object(probe, "build_opener") as opener, redirect_stdout(io.StringIO()):
                response = Response(b"parquet")
                response.read = lambda: self.fail("HEAD read a body")
                opener.return_value.open.return_value = response
                self.assertEqual(probe.request(table, url, "HEAD"), 7)
                self.assertEqual(opener.return_value.open.call_args.args[0].method, "HEAD")
        self.assertIsNone(probe.NoRedirect().redirect_request())

    def test_log_and_throttle(self):
        body = json.dumps({"result": {"transactionHash": probe.TX, "logs": []}}).encode()
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            log = Path(tmp) / "test.md"
            with patch.object(probe, "LOG", log), patch.object(probe, "build_opener") as opener:
                opener.return_value.open.side_effect = [Response(body), Response(b"", 429)]
                with redirect_stdout(io.StringIO()):
                    probe.check_receipt()
                    with self.assertRaises(probe.SourceBlocked):
                        probe.check_receipt()
            record = log.read_text()
            self.assertIn(hashlib.sha256(body).hexdigest(), record)
            self.assertIn(probe.TX, record)
            self.assertIn("| 1 |", record)
            self.assertEqual(len(record.splitlines()), 1)

    def test_internal_paging(self):
        count, note = probe.calls(b'{"items":[{"index":0}],"next_page_params":{"index":1}}')
        self.assertEqual(count, 1)
        self.assertIn("next_page=True", note)
        with self.assertRaises(KeyError):
            probe.calls(b'{"message":"blocked"}')

    def test_synthetic_archive(self):
        first = datetime.combine(probe.FIRST, datetime.min.time(), timezone.utc)
        start = int(first.timestamp()) * 1000000
        raw = io.BytesIO()
        with ZipFile(raw, "w", ZIP_DEFLATED) as archive:
            with archive.open(f"ETHUSDT-1s-{probe.FIRST}.csv", "w") as output:
                for i in range(86400):
                    t = start + i * 1000000
                    output.write(f"{t},1,1,1,1,0,{t + 999999},0,0,0,0,0\n".encode())
        self.assertEqual(probe.klines(raw.getvalue())[0], 86400)
        digest = hashlib.sha256(raw.getvalue()).hexdigest()
        check = f"{digest}  ETHUSDT-1s-{probe.FIRST}.zip".encode()
        self.assertEqual(probe.checksum(check)[0], 1)
