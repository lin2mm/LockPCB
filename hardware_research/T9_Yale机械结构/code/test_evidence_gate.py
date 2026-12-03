import unittest
from evidence_gate import audit
class YaleEvidenceGateTests(unittest.TestCase):
    def test_exterior_only_record_cannot_pass(self):
        r=audit({'exact_model':'Yale Linus L2','external_dimensions':'52x146x46 mm'})
        self.assertEqual(r['evidence_fields_present'],1)
        self.assertFalse(r['fit_or_safety_approved'])
        self.assertIn('key_override_test',r['missing_fields'])
    def test_even_complete_evidence_does_not_auto_approve(self):
        record={k:'documented' for k in ('exact_model','internal_mechanism_photos','motor_or_gear_data','key_override_test','adapter_geometry','measured_torque','test_conditions')}
        self.assertFalse(audit(record)['fit_or_safety_approved'])
