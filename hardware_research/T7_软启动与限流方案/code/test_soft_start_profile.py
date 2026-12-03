import unittest
from soft_start_profile import pwm_schedule

class SoftStartProfileTests(unittest.TestCase):
    def test_user_requested_30_to_85_percent_over_20ms(self):
        profile = pwm_schedule(30, 85, 20, 1)
        self.assertEqual(profile[0], (0, 30))
        self.assertEqual(profile[-1], (20, 85))
        self.assertEqual(len(profile), 21)
        self.assertTrue(all(profile[i][1] <= profile[i+1][1] for i in range(20)))

    def test_invalid_duty_rejected(self):
        with self.assertRaises(ValueError):
            pwm_schedule(110, 85)

if __name__ == "__main__":
    unittest.main()
