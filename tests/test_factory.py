import copy
import unittest
from scripts.factory_dispatch import select
from scripts.factory_contract import digest, validate
from scripts.axe_adapter import normalize
from scripts.aase_gate import compare
import datetime as dt

M={"schema":1,"owner":"owner","tasks":[{"issue":3,"id":"one","title":"one","depends":[]},{"issue":4,"id":"two","title":"two","depends":[3]}]}
def issues():
    return [{"number":i,"title":t,"state":"open","user":{"login":"owner"},"body":"UNTRUSTED"} for i,t in [(3,"one"),(4,"two")]]
def chain():
    base={"mode":"fixture","issue":3,"base_sha":"a"*40}
    p=base|{"stage":"copilot-plan"}
    c=base|{"stage":"claude-build","plan_sha256":digest(p),"candidate":"synthetic"}
    r=base|{"stage":"codex-review","candidate_sha256":digest(c),"decision":"approve","findings":[]}
    return p,c,r
def axe():
    return {"testEngine":{"name":"axe-core","version":"4.14.1"},"violations":[{"id":"label","impact":"critical","nodes":[{"target":["#input"]}]}],"incomplete":[]}

class FactoryTests(unittest.TestCase):
    def test_select(self):
        self.assertEqual(select(M,issues(),[])["issue"],3)
    def test_next(self):
        i=issues();i[0].update(state="closed",state_reason="completed")
        self.assertEqual(select(M,i,[])["issue"],4)
    def test_open_pr(self):
        self.assertEqual(select(M,issues(),[{"state":"open"}])["status"],"held")
    def test_untrusted(self):
        i=issues();i[0]["user"]["login"]="outsider"
        self.assertEqual(select(M,i,[])["status"],"held")
    def test_not_planned(self):
        i=issues();i[0].update(state="closed",state_reason="not_planned")
        self.assertEqual(select(M,i,[])["status"],"held")
    def test_complete(self):
        i=issues()
        for v in i: v.update(state="closed",state_reason="completed")
        self.assertEqual(select(M,i,[])["status"],"complete")
    def test_fixture_never_merges(self):
        self.assertFalse(validate(*chain(),fixture=True)["merge_allowed"])
    def test_fixture_cannot_promote(self):
        with self.assertRaises(ValueError): validate(*chain())
    def test_digest(self):
        p,c,r=chain();c["candidate"]="tampered"
        with self.assertRaises(ValueError): validate(p,c,r,fixture=True)
    def test_review_reject(self):
        p,c,r=chain();r["decision"]="reject"
        with self.assertRaises(ValueError): validate(p,c,r,fixture=True)
    def test_live_refused(self):
        p,c,r=chain();p["mode"]="live"
        with self.assertRaises(ValueError): validate(p,c,r,fixture=True)
    def test_axe_normalize(self):
        a=normalize(axe(),"route","a"*40,completed=True)
        b=normalize(axe(),"route","b"*40,completed=True)
        self.assertEqual(a["findings"],b["findings"])
        self.assertEqual(a["findings"][0]["severity"],"critical")
    def test_axe_new_critical_blocks(self):
        raw=axe();old=copy.deepcopy(raw);old["violations"]=[]
        a=normalize(old,"route","a"*40,completed=True)
        b=normalize(raw,"route","b"*40,completed=True)
        self.assertEqual(len(compare(a,b,[],dt.date(2026,12,3))["blocked"]),1)
    def test_incomplete_retained(self):
        a=axe();a["incomplete"]=[{"id":"contrast","nodes":[{"target":["p"]}]}]
        self.assertEqual(len(normalize(a,"route","a"*40,completed=True)["incomplete"]),1)
    def test_scan_not_completed(self):
        with self.assertRaises(ValueError): normalize(axe(),"route","a"*40,completed=False)
    def test_unknown_impact(self):
        a=axe();a["violations"][0]["impact"]=None
        with self.assertRaises(ValueError): normalize(a,"route","a"*40,completed=True)

if __name__=="__main__":
    unittest.main()
