import datetime as dt
import unittest
from scripts.aase_gate import compare

TODAY = dt.date(2026, 11, 29)

def report(*findings, **changes):
    return dict(schema_version=1, scope="synthetic", tool="fixture/1", commit="a"*40,
                status="completed", findings=[dict(fingerprint=k, severity=v) for k,v in findings]) | changes

def exception(expires="2026-12-01"):
    return dict(fingerprint="new", scope="synthetic", owner="fixture-owner", rationale="synthetic example", expires=expires)

class GateTests(unittest.TestCase):
    def test_existing_debt(self):
        value = report(("old","serious"))
        self.assertEqual(compare(value,value,[],TODAY)["existing_debt"], ["old"])
    def test_new_critical(self):
        self.assertEqual(compare(report(),report(("new","critical")),[],TODAY)["blocked"], ["new"])
    def test_escalation(self):
        self.assertEqual(compare(report(("new","moderate")),report(("new","serious")),[],TODAY)["blocked"], ["new"])
    def test_minor_not_blocked(self):
        self.assertEqual(compare(report(),report(("new","minor")),[],TODAY)["blocked"], [])
    def test_valid_exception(self):
        self.assertEqual(compare(report(),report(("new","critical")),[exception()],TODAY)["waived"], ["new"])
    def test_expired_exception(self):
        self.assertEqual(compare(report(),report(("new","critical")),[exception("2026-11-29")],TODAY)["blocked"], ["new"])
    def test_missing_evidence(self):
        with self.assertRaises(ValueError):
            compare(report(),report(status="failed"),[],TODAY)
    def test_scope_mismatch(self):
        with self.assertRaises(ValueError):
            compare(report(),report(scope="other"),[],TODAY)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            compare(report(),report(("x","minor"),("x","serious")),[],TODAY)
    def test_invalid_exception(self):
        with self.assertRaises(ValueError):
            compare(report(),report(),[{"fingerprint":"new"}],TODAY)
    def test_tool_mismatch(self):
        with self.assertRaises(ValueError):
            compare(report(),report(tool="fixture/2"),[],TODAY)

if __name__ == "__main__":
    unittest.main()
