"""Check that each combined download covers the designs offered in the catalogue."""
import hashlib
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import yaml

from working_3mf import designs, slugify


class PrintCollectionTests(unittest.TestCase):
    def test_end_caps_have_integral_roofs_and_support_free_plates(self):
        root = Path(__file__).resolve().parents[1]
        for record, identity, _ in designs():
            if not record.get("integral_end_roof"):
                continue
            with self.subTest(part=identity), ZipFile(root/"parts"/identity/"working.3mf") as archive:
                objects = ET.fromstring(archive.read("Metadata/model_settings.config")).findall("object")
                names = [obj.find("metadata[@key='name']").get("value") for obj in objects]
                self.assertCountEqual(names, ["End cap","Puzzle key 1","Puzzle key 2","M3 screw joiner"])
                for obj in objects:
                    self.assertEqual(obj.find("metadata[@key='enable_support']").get("value"), "0")

    def test_all_and_width_downloads_cover_their_designs(self):
        root = Path(__file__).resolve().parents[1]
        entries = list(designs())
        for width in (None, 1, 1.5, 2, 3):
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
