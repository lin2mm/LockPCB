import unittest
from adapter_load_screen import screen
class AdapterLoadTests(unittest.TestCase):
    def test_scenario_requires_100n_tangential_force(self):
        r=screen(.5,.005,150,.5)
        self.assertAlmostEqual(r.tangential_force_n,100)
        self.assertAlmostEqual(r.friction_torque_nm,.375)
        self.assertAlmostEqual(r.safety_factor,.75)
        self.assertLess(r.torque_margin_nm,0)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): screen(.5,0,100,.3)
