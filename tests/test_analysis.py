import unittest
from pathlib import Path
import sys
import tempfile
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze_fm import DEFAULT_DATA, load_data, kpi_summary, grouped_performance, quality_checks, export_analysis


class TestFMAnalytics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = load_data(DEFAULT_DATA)

    def test_dataset_has_unique_ids(self):
        self.assertTrue(self.df["request_id"].is_unique)
        self.assertGreaterEqual(len(self.df), 300)

    def test_status_partition_is_consistent(self):
        self.assertEqual(
            len(self.df),
            int(self.df["is_completed"].sum() + self.df["is_cancelled"].sum() + self.df["is_active"].sum()),
        )

    def test_sla_only_applies_to_completed_valid_records(self):
        invalid = self.df[~self.df["is_completed"]]
        self.assertFalse(invalid["within_sla"].any())
        eligible = self.df[self.df["is_completed"] & self.df["resolution_hours"].notna() & self.df["sla_hours"].gt(0)]
        expected = (eligible["resolution_hours"] <= eligible["sla_hours"])
        self.assertEqual(self.df.loc[eligible.index, "within_sla"].astype(bool).tolist(), expected.astype(bool).tolist())

    def test_kpi_summary_contains_core_metrics(self):
        names = set(kpi_summary(self.df)["KPI"])
        self.assertTrue({"Total Requests", "SLA Compliance", "Active Backlog"}.issubset(names))

    def test_grouped_performance_reconciles_volume(self):
        by_zone = grouped_performance(self.df, "zone")
        self.assertEqual(int(by_zone["total_requests"].sum()), len(self.df))

    def test_quality_checks_are_returned(self):
        checks = quality_checks(self.df)
        self.assertGreaterEqual(len(checks), 4)
        self.assertTrue(set(checks["Status"]).issubset({"PASS", "WARN", "FAIL"}))

    def test_export_creates_expected_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = export_analysis(self.df, tmp)
            names = {p.name for p in paths}
            self.assertIn("kpi_summary.csv", names)
            self.assertIn("root_cause_pareto.csv", names)
            self.assertTrue(all(p.exists() for p in paths))


if __name__ == "__main__":
    unittest.main()
