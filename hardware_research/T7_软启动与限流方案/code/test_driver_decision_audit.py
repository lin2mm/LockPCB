import unittest
from driver_decision_audit import CANDIDATES, evaluate

class DriverScreenTests(unittest.TestCase):
    def test_drv8213_peak_is_not_sustained_2a_rating(self):
        r = evaluate(CANDIDATES[0], 3.0, 4.2, 2.0, 0.3)
        self.assertFalse(r['peak_is_sustained'])
        self.assertIsNone(r['rms_headroom_a_vs_stall_hypothesis'])
        self.assertIn('4.2 us', r['caveat'])

    def test_drv8214_matches_hypothetical_2a_stall_numeric_ceiling_only(self):
        r = evaluate(CANDIDATES[1], 3.0, 4.2, 2.0, 0.3)
        self.assertTrue(r['supply_entirely_in_range'])
        self.assertEqual(r['rms_headroom_a_vs_stall_hypothesis'], 0.0)
        self.assertAlmostEqual(r['ideal_bridge_conduction_loss_w_at_stall_hypothesis'], 0.96)
        self.assertIn('screen only', r['status'])

    def test_drv8234_not_in_range_for_direct_1s_supply(self):
        r = evaluate(CANDIDATES[2], 3.0, 4.2, 2.0, 0.3)
        self.assertFalse(r['voltage_overlap'])
        self.assertFalse(r['supply_entirely_in_range'])
        self.assertAlmostEqual(r['ideal_bridge_conduction_loss_w_at_stall_hypothesis'], 2.4)

    def test_bad_envelope_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(CANDIDATES[0], 4.2, 3.0, 2.0, 0.3)

if __name__ == '__main__':
    unittest.main()
