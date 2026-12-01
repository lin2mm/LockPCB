import unittest, math
class ModelEquationTest(unittest.TestCase):
 def test_sag_equation(self): self.assertAlmostEqual(3.7-2*(.08+.05),3.44)
 def test_capacitor_bound(self): self.assertAlmostEqual(2*.05/(1000e-6),100)
 def test_shunt_power(self): self.assertAlmostEqual(2**2*.05,.2)
if __name__=="__main__": unittest.main()
