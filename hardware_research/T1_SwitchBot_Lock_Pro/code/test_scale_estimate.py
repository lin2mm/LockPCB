import unittest
from scale_estimate import estimate_dimension

class PhotoScaleTests(unittest.TestCase):
    def test_known_reference(self):
        result = estimate_dimension(measured_pixels=250, reference_pixels=100, reference_mm=10,
                                    pixel_uncertainty=0, reference_uncertainty_mm=0)
        self.assertEqual(result.millimeters, 25)
        self.assertEqual(result.scale_px_per_mm, 10)
        self.assertEqual(result.uncertainty_mm, 0)

    def test_uncertainty_is_reported(self):
        result = estimate_dimension(250, 100, 10, pixel_uncertainty=1, reference_uncertainty_mm=0.2)
        self.assertGreater(result.uncertainty_mm, 0)

    def test_invalid_reference_rejected(self):
        with self.assertRaises(ValueError):
            estimate_dimension(50, 0, 10)

if __name__ == "__main__":
    unittest.main()
