"""Verify dataset construction only; no fit, prediction, or model evaluation."""

import csv
import math
import tempfile
import unittest
from pathlib import Path

from generate_data import generate


class DatasetGenerationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.first = Path(self.temp.name) / "first"
        self.second = Path(self.temp.name) / "second"
        generate(self.first)
        generate(self.second)

    def test_reproducible_bytes(self):
        for split in ("train", "development", "test"):
            with self.subTest(split=split):
                self.assertEqual(
                    (self.first / f"{split}.csv").read_bytes(),
                    (self.second / f"{split}.csv").read_bytes(),
                    "Repeated generation must be byte-identical",
                )

    def test_schema_counts_disjointness_and_coverage(self):
        seen = set()
        for split, expected in (("train", 210), ("development", 45), ("test", 45)):
            with self.subTest(split=split):
                with (self.first / f"{split}.csv").open(
                    encoding="utf-8", newline=""
                ) as file:
                    reader = csv.DictReader(file)
                    self.assertEqual(reader.fieldnames, ["sample_id", "x", "y"])
                    ids = set()
                    count = 0
                    for row in reader:
                        count += 1
                        sample_id = int(row["sample_id"])
                        self.assertNotIn(sample_id, ids)
                        ids.add(sample_id)
                        # Structural input/label validation, not label analysis.
                        x, y = float(row["x"]), float(row["y"])
                        self.assertTrue(math.isfinite(x) and math.isfinite(y))
                        self.assertTrue(-10 <= x <= 10)
                    self.assertEqual(count, expected)
                    self.assertTrue(seen.isdisjoint(ids))
                    seen.update(ids)
        self.assertEqual(seen, set(range(1, 301)))

    def test_checked_in_snapshot_matches_generator(self):
        data = Path(__file__).resolve().parent / "data"
        for split in ("train", "development", "test"):
            with self.subTest(split=split):
                self.assertEqual(
                    (data / f"{split}.csv").read_bytes(),
                    (self.first / f"{split}.csv").read_bytes(),
                    "Committed snapshot differs from the fixed generator",
                )


if __name__ == "__main__":
    unittest.main()
