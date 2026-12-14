"""Small synthetic daily files. Never fetch or rank prices."""

import hashlib
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

from src import g1_prices as prices
from src.select_event import SECOND, parse_utc


class PriceChecks(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(folder.cleanup)
        self.raw = Path(folder.name)
        self.path = self.raw / Path(prices.zip_url(prices.FIRST)).name
        self.ledger = self.raw / "ledger.md"
        settings = patch.multiple(prices, RAW=self.raw, LOG=self.ledger, DAY=3)
        settings.start()
        self.addCleanup(settings.stop)

    def archive(self, seconds):
        start = parse_utc(f"{prices.FIRST}T00:00:00Z")
        rows = []
        for offset in seconds:
            t = start + offset * SECOND
            rows.append(f"{t},1,1,1,1,0,{t + SECOND - 1},0,0,0,0,0\n")
        buf = io.BytesIO()
        with ZipFile(buf, "w") as archive:
            archive.writestr(self.path.with_suffix(".csv").name, "".join(rows))
        return buf.getvalue()

    def test_download_then_offline(self):
        data = self.archive([0, 1, 2])
        digest = hashlib.sha256(data).hexdigest()
        check = f"{digest}  {self.path.name}".encode()
        responses = [io.BytesIO(raw) for raw in (check, data)]
        for response in responses:
            response.status = 200
        with patch.object(prices, "open_urllib", side_effect=responses) as get:
            for download in (True, False):
                expected, size = prices.load(prices.FIRST, self.path, download)
                self.assertEqual((expected, size), (digest, len(check)))
                result = prices.load(prices.FIRST, self.path, download, expected)
                self.assertEqual(result, (digest, len(data)))
            self.assertEqual(get.call_count, 2)
        check_row, zip_row = self.ledger.read_text().splitlines()
        self.assertIn(hashlib.sha256(check).hexdigest(), check_row)
        self.assertIn(f"| 3 | `{digest}`", zip_row)

    def test_corrupt_or_misnamed(self):
        with self.assertRaises(ValueError):
            prices.expected_hash(b"0" * 64 + b"  other.zip", self.path.name)
        self.path.write_bytes(b"invalid zip")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            prices.load(prices.FIRST, self.path, False, "0" * 64)

    def test_each_day_must_be_complete_and_ordered(self):
        for offsets in ([0, 1], [1, 2, 3], [0, 2, 3], [0, 1, 1], [0, 2, 1], [0, 1, 2, 3]):
            with self.subTest(offsets=offsets), self.assertRaises(ValueError):
                self.path.write_bytes(self.archive(offsets))
                prices.check_day(self.path, prices.FIRST)
