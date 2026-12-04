"""Check that each combined download covers the designs offered in the catalogue."""
import hashlib
from pathlib import Path
import unittest

import yaml

from working_3mf import designs, slugify


class PrintCollectionTests(unittest.TestCase):
    def test_all_and_width_downloads_cover_their_designs(self):
        root = Path(__file__).resolve().parents[1]
        entries = list(designs())
        for width in (None, 1, 1.5, 3):
            folder = root / "output" / ("main" if width is None else f"{slugify(width)}_width")
            with self.subTest(folder=folder.name):
                expected = [identity for record, identity, _ in entries if width is None or record["width"] == width]
                index = yaml.safe_load((folder / "plates.yaml").read_bytes())
                actual = []
                for volume in index["files"]:
                    archive = folder / volume["file"]
                    self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), volume["sha256"])
                    actual.extend(plate["part_id"] for plate in volume["plates"])
                self.assertEqual(actual, expected)
