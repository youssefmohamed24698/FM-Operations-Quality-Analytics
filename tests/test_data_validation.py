import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze_fm import DEFAULT_DATA, load_data


class TestInputValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = pd.read_csv(DEFAULT_DATA)

    def load_frame(self, frame):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            frame.to_csv(path, index=False)
            return load_data(path)

    def test_missing_required_column_is_rejected(self):
        frame = self.source.drop(columns=["service_category"])
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            self.load_frame(frame)

    def test_duplicate_request_ids_are_rejected(self):
        frame = pd.concat([self.source, self.source.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "unique"):
            self.load_frame(frame)

    def test_invalid_creation_timestamp_is_rejected(self):
        frame = self.source.copy()
        frame.loc[0, "created_at"] = "not-a-timestamp"
        with self.assertRaisesRegex(ValueError, "created_at"):
            self.load_frame(frame)

    def test_non_positive_sla_target_is_rejected(self):
        frame = self.source.copy()
        frame.loc[0, "sla_hours"] = 0
        with self.assertRaisesRegex(ValueError, "positive"):
            self.load_frame(frame)


if __name__ == "__main__":
    unittest.main()
