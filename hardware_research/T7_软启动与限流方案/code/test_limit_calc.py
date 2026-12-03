import unittest
from limit_calc import shunt_result, trip_current, bounded_limit

class LimitCalculatorTests(unittest.TestCase):
    def test_20_milliohm_at_two_amps(self):
        result = shunt_result(2.0, 0.020, pulse_s=0.050, duty=0.1)
        self.assertAlmostEqual(result.trip_voltage_v, 0.040)
        self.assertAlmostEqual(result.instantaneous_power_w, 0.080)
        self.assertAlmostEqual(result.pulse_energy_j, 0.004)
        self.assertAlmostEqual(result.average_power_w, 0.008)

    def test_threshold_to_current(self):
        self.assertAlmostEqual(trip_current(0.040, 0.020), 2.0)

    def test_limits_choose_minimum_and_reject_invalid(self):
        self.assertEqual(bounded_limit(1.0, 2.0, 3.0, 0.8), 0.8)
        with self.assertRaises(ValueError):
            bounded_limit(1, 0, 3, 1)

if __name__ == "__main__":
    unittest.main()
