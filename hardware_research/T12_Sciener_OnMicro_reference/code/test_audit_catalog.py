import unittest
from pathlib import Path
from audit_catalog import audit

class CatalogTranscriptTests(unittest.TestCase):
    def test_sciener_capture_has_models_sizes_and_ble_entry_but_no_chip_claim(self):
        path = Path(__file__).resolve().parents[1] / "sciener_catalog_capture.md"
        result = audit(path)
        self.assertGreaterEqual(result["catalog_rows"], 35)
        self.assertEqual(result["ble_sn9243_rows"], 1)
        self.assertFalse(result["chipset_disclosed_in_capture"])

if __name__ == "__main__":
    unittest.main()
