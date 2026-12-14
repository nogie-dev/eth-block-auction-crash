"""In-memory responses only, including the source availability checks."""

import hashlib
import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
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

    def test_curl_coverage_only_heads_in_draft_window(self):
        argv = ["probe", "--coverage", "--curl", "--source", "xatu"]
        with patch.object(sys, "argv", argv), patch.object(probe.time, "sleep"), \
                patch.object(probe.subprocess, "check_output") as run, \
                patch.object(probe, "build_opener") as opener, redirect_stdout(io.StringIO()):
            run.return_value = b"HTTP/2 200\r\ncontent-length: 42\r\n\r\n"
            self.assertEqual(probe.main(), 0)
            opener.assert_not_called()
        urls = []
        for call in run.call_args_list:
            args, = call.args
            self.assertIn("--head", args)
            self.assertNotIn("--location", args)
            self.assertNotIn("-L", args)
            urls.append(args[-1])
        self.assertEqual(urls, [probe.partition(t, probe.FIRST + timedelta(days=d))
                                for t in probe.CATALOG for d in range(90)])

    def test_curl_fields_headers_and_body_hash(self):
        body = b'{"items":[{"index":0},{"index":1,"error":null}],"next_page_params":null}'
        reply = (b"HTTP/2 200\r\nX-RateLimit-Limit: 12\r\nX-Rate-Limit-Remaining: 11\r\n"
                 b"X-RateLimit-Reset: 30\r\nSet-Cookie: ignored\r\n\r\n" + body)
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            log = Path(tmp) / "test.md"
            with patch.object(probe, "LOG", log), patch.object(probe.time, "sleep"), \
                    patch.object(sys, "argv", ["probe", "--curl", "--source", "internal"]), \
                    patch.object(probe.subprocess, "check_output", return_value=reply) as run, \
                    redirect_stdout(io.StringIO()):
                self.assertEqual(probe.main(), 0)
                run.assert_called_once()
                self.assertTrue(run.call_args.args[0][-1].endswith("/internal-transactions"))
            record = log.read_text()
        self.assertIn(hashlib.sha256(body).hexdigest(), record)
        self.assertIn("next_page=False, fields=error(1/2),index", record)
        for key in ("X-RateLimit-Limit", "X-Rate-Limit-Remaining", "X-RateLimit-Reset"):
            self.assertIn(key, record)
        self.assertNotIn("ignored", record)

    def test_curl_block_stops_host(self):
        reply = b"HTTP/2 429\r\nRetry-After: 5\r\n\r\nbusy"
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            log = Path(tmp) / "test.md"
            with patch.object(probe, "LOG", log), patch.object(probe.time, "sleep"), \
                    patch.object(sys, "argv", ["probe", "--curl", "--source", "blockscout"]), \
                    patch.object(probe.subprocess, "check_output", return_value=reply) as run, \
                    redirect_stdout(io.StringIO()):
                self.assertEqual(probe.main(), 1)
                run.assert_called_once()
                args, = run.call_args.args
                self.assertTrue(args[-1].endswith("/eth-rpc"))
                self.assertIn("--data-binary", args)
            record = log.read_text()
        self.assertIn("Retry-After", record)
        self.assertIn("HTTP 429", record)
        self.assertIn(hashlib.sha256(b"busy").hexdigest(), record)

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

    def test_checksum_mismatch_stops_before_unzip(self):
        def fetch(name, url, method, inspect):
            self.assertEqual(method, "GET")
            if name == "checksum":
                return f"{'0' * 64}  ETHUSDT-1s-{probe.FIRST}.zip".encode()
            inspect(b"invalid archive")

        with self.assertRaisesRegex(ValueError, "sha256 mismatch"):
            probe.binance_sample(fetch)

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
