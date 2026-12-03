import unittest
from cell_screen import screen_pulse

class CellScreenTests(unittest.TestCase):
    def test_ncr18500a_claimed_max_does_not_approve_2a_stall(self):
        result = screen_pulse(2.0, 3.88, rating_definition_verified=False)
        self.assertAlmostEqual(result.margin_a, 1.88)
        self.assertTrue(result.numerical_headroom_pass)
        self.assertFalse(result.rating_definition_verified)
        self.assertIn("not approved", result.decision)

    def test_above_limit_is_rejected(self):
        result = screen_pulse(4.0, 3.88)
        self.assertFalse(result.numerical_headroom_pass)
        self.assertIn("fails", result.decision)

    def test_invalid_inputs_fail(self):
        with self.assertRaises(ValueError):
            screen_pulse(-1, 3.88)

if __name__ == "__main__":
    unittest.main()
