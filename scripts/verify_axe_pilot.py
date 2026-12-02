"""Check real scanner evidence; no simulated accessibility findings."""
import datetime as dt
import json
import sys
from pathlib import Path
from scripts.axe_adapter import normalize
from scripts.aase_gate import compare

BEFORE = "83aac8783ab3733d422b097dc908f2d731f9ae8f"
AFTER = "0838d25c559691943e8a0da7583976432d1fe994"

def verify(data):
    old, current = data["old"], data["current"]
    if old["commit"] != BEFORE or current["commit"] != AFTER:
        raise ValueError("unexpected source revisions")
    a=normalize(old,old["scope"],old["commit"],completed=old["completed"])
    b=normalize(current,current["scope"],current["commit"],completed=current["completed"])
    day=dt.datetime.now(dt.timezone.utc).date()
    forward=compare(a,b,[],day)
    reverse=compare(b,a,[],day)
    old_labels={f["fingerprint"] for f in a["findings"] if f["rule"]=="label" and f["severity"]=="critical"}
    new_labels={f["fingerprint"] for f in b["findings"] if f["rule"]=="label" and f["severity"]=="critical"}
    if not old_labels or new_labels or forward["blocked"] or not old_labels.issubset(reverse["blocked"]):
        raise ValueError("expected observed critical label removal and reverse regression block")
    return {"scope":a["scope"],"tool":a["tool"],"before":a["commit"],"after":b["commit"],
            "before_findings":a["findings"],"after_findings":b["findings"],
            "before_incomplete":len(a["incomplete"]),"after_incomplete":len(b["incomplete"]),
            "forward":forward,"reverse":reverse,
            "limitations":"Initial public route only; unavailable benchmark data; not manual or WCAG conformance."}
if __name__=="__main__":
    print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2))
