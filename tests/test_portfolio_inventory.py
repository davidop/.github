import datetime
import unittest
from scripts.portfolio_inventory import classify, public_export

NOW = datetime.datetime(2026, 12, 5, tzinfo=datetime.timezone.utc)
BASE = dict(full_name="owner/demo", owner={"login": "owner"}, archived=False,
            fork=False, scope="personal", visibility="public",
            pushed_at="2026-12-01T00:00:00Z")

class PortfolioTests(unittest.TestCase):
    def test_candidate(self):
        self.assertEqual(classify(BASE, "owner", NOW), "candidate")

    def test_unknowns(self):
        for key in ("owner", "archived", "fork", "scope", "visibility", "pushed_at"):
            with self.subTest(key=key):
                self.assertEqual(classify({k:v for k,v in BASE.items() if k != key}, "owner", NOW), "review")

    def test_exclusions(self):
        for changes, expected in [({"fork": True}, "exclude-fork"),
                                  ({"archived": True}, "exclude-archived"),
                                  ({"scope": "client"}, "exclude-scope"),
                                  ({"owner": {"login": "other"}}, "exclude-owner")]:
            self.assertEqual(classify(dict(BASE, **changes), "owner", NOW), expected)

    def test_export(self):
        private = dict(BASE, visibility="private")
        self.assertEqual(public_export([BASE], "owner", NOW, []), [])
        self.assertEqual(public_export([private], "owner", NOW, ["owner/demo"]), [])
        self.assertEqual(public_export([BASE], "owner", NOW, ["owner/demo"]), ["owner/demo"])

    def test_stale(self):
        self.assertEqual(classify(dict(BASE, pushed_at="2020-01-01T00:00:00Z"), "owner", NOW), "review")
