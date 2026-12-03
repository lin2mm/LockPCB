import unittest
from annual_energy import annual_budget

class AnnualEnergyTests(unittest.TestCase):
    def test_user_assumption_300ma_15s_ten_cycles_and_30ua(self):
        result = annual_budget(0.3, 1.5, 10, 30e-6)
        self.assertAlmostEqual(result.motor_mAh_year, 456.25)
        self.assertAlmostEqual(result.standby_mAh_year, 262.8)
        self.assertAlmostEqual(result.total_mAh_year, 719.05)

    def test_zero_activity(self):
        result = annual_budget(0, 0, 0, 0)
        self.assertEqual(result.total_mAh_year, 0)

    def test_negative_input_rejected(self):
        with self.assertRaises(ValueError):
            annual_budget(-0.3, 1, 10, 0)

if __name__ == "__main__":
    unittest.main()
