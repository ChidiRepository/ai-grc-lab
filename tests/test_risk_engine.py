import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'scripts')))

from risk_engine import analyze_alert, generate_risk_register

class TestRiskEngine(unittest.TestCase):
    """Unit tests for the 9-Model AI Risk Engine."""

    def test_brute_force_alert(self):
        """Verify brute force alerts receive high likelihood and risk score."""
        res = analyze_alert("Brute force attack on admin account from IP 192.168.1.100")
        self.assertIn("Likelihood", res)
        self.assertIn("Impact", res)
        self.assertGreaterEqual(res["Likelihood"], 3)
        self.assertIn("T1110", res["MITRE_ATTACK"])

    def test_malware_alert(self):
        """Verify malware alert maps to T1203."""
        res = analyze_alert("Malware detected: Trojan.Win32.Generic on host WS-001")
        self.assertIn("T1203", res["MITRE_ATTACK"])
        self.assertGreaterEqual(res["Impact"], 4)

    def test_generate_risk_register_dataframe(self):
        """Verify DataFrame columns and calculation."""
        alerts = ["Failed login attempt", "Malware detected on server"]
        df = generate_risk_register(alerts)
        self.assertEqual(len(df), 2)
        self.assertIn("Risk_Score", df.columns)
        self.assertIn("Severity", df.columns)
        self.assertTrue((df["Risk_Score"] == df["Likelihood"] * df["Impact"]).all())

if __name__ == "__main__":
    unittest.main()
