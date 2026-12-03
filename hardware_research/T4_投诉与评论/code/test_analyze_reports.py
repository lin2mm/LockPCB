import csv
import tempfile
import unittest
from pathlib import Path
from analyze_reports import analyze, REQUIRED

class ReportAnalysisTests(unittest.TestCase):
    def create(self, rows):
        tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", delete=False)
        with tmp:
            writer = csv.DictWriter(tmp, fieldnames=sorted(REQUIRED))
            writer.writeheader()
            writer.writerows(rows)
        self.addCleanup(Path(tmp.name).unlink, missing_ok=True)
        return Path(tmp.name)

    def row(self, **updates):
        data = dict(report_id="r1", source_url="https://example.test/post", brand="BrandA", model="Model1",
                    symptom="jam", temperature_C="未报告", battery_type="未报告", battery_state="未报告",
                    door_state="未报告", measured_value="", value_unit="", observed_failure="jam",
                    source_class="user report")
        data.update(updates)
        return data

    def test_deduplicates_same_url_id_and_reports_denominator(self):
        result = analyze(self.create([self.row(), self.row(brand="BrandA")]))
        self.assertEqual(result["unique_rows"], 1)
        self.assertEqual(result["duplicates_removed"], 1)
        self.assertEqual(result["sample_denominator"], 1)
        self.assertIn("not product-population failure rates", result["interpretation"])

    def test_numeric_min_max_only_when_measured_and_failure_linked(self):
        rows = [self.row(report_id="a", measured_value="0.4", value_unit="A"),
                self.row(report_id="b", source_url="https://example.test/b", measured_value="1.2", value_unit="A")]
        result = analyze(self.create(rows))
        self.assertEqual(result["numeric_min_max_with_failure"]["A"]["min"], 0.4)
        self.assertEqual(result["numeric_min_max_with_failure"]["A"]["max"], 1.2)

    def test_empty_numeric_reports_have_no_fake_measurement(self):
        result = analyze(self.create([self.row()]))
        self.assertEqual(result["numeric_min_max_with_failure"], {})

if __name__ == "__main__":
    unittest.main()
