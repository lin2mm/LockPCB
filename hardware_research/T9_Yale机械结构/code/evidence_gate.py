#!/usr/bin/env python3
"""Audit Yale retrofit evidence completeness; never turns missing fields into fit claims."""
REQUIRED = ('exact_model','internal_mechanism_photos','motor_or_gear_data','key_override_test',
            'adapter_geometry','measured_torque','test_conditions')
def audit(record):
    missing=[key for key in REQUIRED if record.get(key) in (None,'','unknown','未找到','TBD')]
    present=len(REQUIRED)-len(missing)
    return {'required_fields':len(REQUIRED),'evidence_fields_present':present,'missing_fields':missing,
            'evidence_completeness_ratio':present/len(REQUIRED),
            'fit_or_safety_approved':False if missing else bool(record.get('fit_or_safety_approved',False)),
            'note':'Completeness is not compatibility or safety validation.'}
