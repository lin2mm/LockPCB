import unittest
from cell_power_sensitivity import cell_sag, capacitor_hold_up, voltage_margin

class CellPowerSensitivityTests(unittest.TestCase):
    def test_reported_candidate_resistance_scenario_not_cell_guarantee(self):
        p = cell_sag(2.0, 0.038, 3.0)
        self.assertAlmostEqual(p.sag_v, 0.076)
        self.assertAlmostEqual(p.cell_loss_w, 0.152)
        self.assertAlmostEqual(p.load_voltage_v, 2.924)

    def test_higher_resistance_sensitivity(self):
        p = cell_sag(2.0, 0.100, 3.0)
        self.assertAlmostEqual(p.sag_v, 0.2)
        self.assertAlmostEqual(p.cell_loss_w, 0.4)

    def test_220uf_hold_up_assumption(self):
        self.assertAlmostEqual(capacitor_hold_up(220e-6, 2.0, 0.5), 55e-6)

    def test_275v_cutoff_is_an_explicit_scenario_not_default(self):
        self.assertAlmostEqual(voltage_margin(3.0, 0.038, 2.0, 2.75), 0.174)
        self.assertAlmostEqual(voltage_margin(3.0, 0.100, 2.0, 2.75), 0.05)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError): cell_sag(2.0, -0.01, 3.0)
        with self.assertRaises(ValueError): capacitor_hold_up(220e-6, 0, .5)

if __name__ == '__main__':
    unittest.main()
