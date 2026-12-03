import unittest
from board_envelope_audit import audit
class BoardEnvelopeTests(unittest.TestCase):
    def test_user_target_with_explicit_half_mm_edge_inset(self):
        r=audit(14,50,.5)
        self.assertEqual(r.gross_area_mm2,700)
        self.assertEqual(r.inset_area_mm2,637)
        self.assertAlmostEqual(r.usable_ratio,.91)
    def test_inset_cannot_consume_board(self):
        with self.assertRaises(ValueError): audit(14,50,7)
