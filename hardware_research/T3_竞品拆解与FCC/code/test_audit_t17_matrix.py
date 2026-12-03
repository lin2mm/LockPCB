import unittest
from pathlib import Path
from audit_t17_matrix import coverage

class CompetitorCoverageTests(unittest.TestCase):
    def test_competitor_ledger_has_quantified_missing_board_fields(self):
        matrix = Path(__file__).resolve().parents[2] / "T17_竞品采集与拆解矩阵" / "competitor_matrix.csv"
        result = coverage(matrix)
        self.assertEqual(result["target_rows"], 21)
        self.assertEqual(result["per_field_documented_counts"]["PCB_dimensions_mm"], 0)
        self.assertEqual(result["rows_with_all_board_fields"], 0)

if __name__ == "__main__":
    unittest.main()
