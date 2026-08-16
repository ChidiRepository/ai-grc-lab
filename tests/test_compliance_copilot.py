import unittest
import json
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scripts')))

from compliance_copilot import gap_analysis

class TestComplianceCopilot(unittest.TestCase):
    """Unit tests for the Compliance Copilot."""

    def test_gap_analysis_json_structure(self):
        """Verify gap analysis produces valid JSON with expected keys."""
        res_str = gap_analysis("# Sample Access Control Policy
MFA is required.", control="A.9.1")
        data = json.loads(res_str)
        self.assertEqual(data["Control"], "A.9.1")
        self.assertIn("Overall_Compliance_Score", data)
        self.assertIn("Gaps", data)

if __name__ == "__main__":
    unittest.main()
