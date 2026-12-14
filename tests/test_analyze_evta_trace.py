import importlib.util
import math
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "analyze_evta_trace.py"
spec = importlib.util.spec_from_file_location("analyze_evta_trace", SCRIPT)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


class AnalyzeEvtaTraceTests(unittest.TestCase):
    def test_summary_energy_torque_and_angles(self):
        content = (
            "t_s,v_bat_V,i_bat_A,v_vm_V,i_motor_A,motor_angle_unwrapped_deg,"
            "cylinder_angle_unwrapped_deg,load_force_N,lever_arm_m,force_angle_deg\n"
            "0,4,1,3.9,0,0,0,2,0.1,90\n"
            "1,4,1,3.8,2,90,45,2,0.1,90\n"
            "2,4,0,3.8,-2,180,90,1,0.1,90\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "trace.csv"
            csv_path.write_text(content, encoding="utf-8")
            rows = module.read_rows(csv_path)
            summary = module.summarize(rows, active_threshold_A=0.05)

        self.assertEqual(summary["row_count"], 3)
        self.assertEqual(summary["duration_s"], 2.0)
        self.assertEqual(summary["battery_voltage_min_V"], 4.0)
        self.assertEqual(summary["vm_voltage_min_V"], 3.8)
        self.assertAlmostEqual(summary["battery_energy_net_Wh"], 6.0 / 3600.0)
        self.assertAlmostEqual(summary["torque_peak_Nm"], 0.2)
        self.assertAlmostEqual(summary["motor_angle_travel_deg"], 180.0)
        self.assertAlmostEqual(summary["cylinder_angle_net_deg"], 90.0)
        self.assertAlmostEqual(summary["motor_current_rms_time_weighted_A"], math.sqrt(4.0 / 3.0))

    def test_requires_monotonic_time(self):
        content = "t_s,v_bat_V,i_bat_A,v_vm_V,i_motor_A\n0,4,0,4,0\n1,4,0,4,0\n1,4,0,4,0\n"
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "trace.csv"
            csv_path.write_text(content, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "strictly increasing"):
                module.read_rows(csv_path)

    def test_does_not_assume_torque_without_force_data(self):
        content = "t_s,v_bat_V,i_bat_A,v_vm_V,i_motor_A\n0,4,0,4,0\n1,4,0,4,0\n"
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "trace.csv"
            csv_path.write_text(content, encoding="utf-8")
            summary = module.summarize(module.read_rows(csv_path), active_threshold_A=0.05)
        self.assertIsNone(summary["torque_peak_Nm"])
        self.assertIsNone(summary["motor_angle_net_deg"])


if __name__ == "__main__":
    unittest.main()
