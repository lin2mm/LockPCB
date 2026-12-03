import unittest
from diagnostic_window import diagnose

class DiagnosticWindowTests(unittest.TestCase):
    def test_sustained_high_current_and_no_motion_is_only_candidate(self):
        d = diagnose([3.7]*6, [2.1]*6, [0]*6, v_min_v=3.0, i_stall_a=2.0, motion_min=.01)
        self.assertTrue(d.jam_candidate)
        self.assertEqual(d.label, 'jam_candidate')

    def test_current_spike_without_consecutive_stall_window_is_not_jam(self):
        d = diagnose([3.7]*6, [2.2, .3, 2.2, .3, 2.2, .3], [0]*6,
                     v_min_v=3.0, i_stall_a=2.0, motion_min=.01, required_consecutive=3)
        self.assertFalse(d.jam_candidate)

    def test_low_voltage_and_jam_are_distinguished(self):
        d = diagnose([2.8]*5, [2.2]*5, [0]*5, v_min_v=3.0, i_stall_a=2.0, motion_min=.01)
        self.assertEqual(d.label, 'low_voltage_and_jam_candidate')

    def test_bad_or_unsynchronized_data_rejected(self):
        with self.assertRaises(ValueError): diagnose([], [], [], v_min_v=3, i_stall_a=2, motion_min=0)
        with self.assertRaises(ValueError): diagnose([3], [2,2], [0], v_min_v=3, i_stall_a=2, motion_min=0)
