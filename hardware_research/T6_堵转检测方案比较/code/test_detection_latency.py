import unittest
from detection_latency import window_latency
class DetectionLatencyTests(unittest.TestCase):
    def test_1khz_10_sample_window(self):
        x=window_latency(1000,10,60)
        self.assertAlmostEqual(x.lower_bound_s,.009)
        self.assertAlmostEqual(x.upper_bound_s,.010)
        self.assertAlmostEqual(x.samples_per_revolution,1000)
    def test_slow_polling_latency(self):
        x=window_latency(50,10)
        self.assertAlmostEqual(x.upper_bound_s,.2)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): window_latency(0,3)
