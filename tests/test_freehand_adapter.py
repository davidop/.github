import unittest
from scripts.freehand_adapter import plan, candidate, verify

ADMISSION = {"status": "selected", "issue": 7, "id": "AASE-05",
             "execution": "held-until-provider-budget-and-runtime-verified"}
REPO = "davidop/.github"
BASE = "a" * 40

class FreeHandTests(unittest.TestCase):
    def setUp(self):
        self.handoff = plan(ADMISSION, REPO, BASE)
        self.patch = b"synthetic patch fixture"

    def test_fixture_never_executes(self):
        self.assertFalse(self.handoff["execution_allowed"])
        self.assertFalse(self.handoff["merge_allowed"])
        self.assertEqual(self.handoff["provider_calls"], 0)

    def test_fixture_roundtrip(self):
        result = candidate(self.handoff, self.patch)
        self.assertEqual(verify(self.handoff, result, self.patch)["status"], "fixture-verified")
        self.assertFalse(result["merge_allowed"])

    def test_live_rejected(self):
        with self.assertRaises(ValueError):
            plan(ADMISSION, REPO, BASE, "live")

    def test_held_dispatch_rejected(self):
        with self.assertRaises(ValueError):
            plan(dict(ADMISSION, status="held"), REPO, BASE)

    def test_repository_rejected(self):
        with self.assertRaises(ValueError):
            plan(ADMISSION, "other/repo", BASE)

    def test_revision_rejected(self):
        with self.assertRaises(ValueError):
            plan(ADMISSION, REPO, "main")

    def test_invalid_task_rejected(self):
        with self.assertRaises(ValueError):
            plan(dict(ADMISSION, issue=True), REPO, BASE)

    def test_patch_tampering_rejected(self):
        result = candidate(self.handoff, self.patch)
        with self.assertRaises(ValueError):
            verify(self.handoff, result, b"modified patch")

    def test_handoff_tampering_rejected(self):
        result = candidate(self.handoff, self.patch)
        with self.assertRaises(ValueError):
            verify(dict(self.handoff, base_sha="b" * 40), result, self.patch)

    def test_promotion_rejected(self):
        result = dict(candidate(self.handoff, self.patch), merge_allowed=True)
        with self.assertRaises(ValueError):
            verify(self.handoff, result, self.patch)

    def test_large_patch_rejected(self):
        with self.assertRaises(ValueError):
            candidate(self.handoff, b"x" * 65537)

    def test_live_handoff_rejected(self):
        with self.assertRaises(ValueError):
            candidate(dict(self.handoff, mode="live"), self.patch)

if __name__ == "__main__":
    unittest.main()
