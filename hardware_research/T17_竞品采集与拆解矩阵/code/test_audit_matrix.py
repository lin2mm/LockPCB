import csv
import tempfile
import unittest
from pathlib import Path
from audit_matrix import audit

FIELDS = ["brand", "model_or_series", "FCC_ID", "source_URL", "source_reliability", "PCB_layers",
          "PCB_dimensions_mm", "MCU", "motor_driver", "battery_and_count", "run_current_A",
          "start_or_stall_current_A", "minimum_voltage_V", "BLE_peak_A", "BLE_sleep_A",
          "temperature_C", "voltage_V", "SOC_percent", "load_condition", "observed_failure",
          "failure_numeric_relation", "manual_teardown_items", "collection_status"]

class MatrixAuditTests(unittest.TestCase):
    def write_rows(self, rows):
        tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", delete=False)
        with tmp:
            writer = csv.DictWriter(tmp, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        self.addCleanup(Path(tmp.name).unlink, missing_ok=True)
        return Path(tmp.name)

    def test_scope_register_is_auditable_but_not_claimed_complete(self):
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        result = audit(root / "competitor_matrix.csv")
        self.assertGreaterEqual(result["rows"], 20)
        self.assertEqual(result["complete_rows"], 0)
        self.assertEqual(result["measured_fields"], 0)
        self.assertFalse(result["missing_columns"])

    def test_measurement_without_environment_is_flagged(self):
        row = {key: "未找到" for key in FIELDS}
        row.update(brand="Test", model_or_series="Motor test", source_URL="https://example.test/report",
                   run_current_A="0.30", temperature_C="未找到", voltage_V="3.7", SOC_percent="100%",
                   load_condition="unloaded", collection_status="partial")
        result = audit(self.write_rows([row]))
        self.assertEqual(len(result["findings"]), 1)
        self.assertIn("temperature_C", result["findings"][0])

    def test_complete_measurement_conditions_pass(self):
        row = {key: "未找到" for key in FIELDS}
        row.update(brand="Test", model_or_series="Motor test", source_URL="https://example.test/report",
                   run_current_A="0.30", temperature_C="25", voltage_V="3.7", SOC_percent="100%",
                   load_condition="unloaded", collection_status="partial")
        self.assertFalse(audit(self.write_rows([row]))["findings"])

if __name__ == "__main__":
    unittest.main()
