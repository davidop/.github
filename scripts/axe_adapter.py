"""Normalize one rendered route's completed axe report for AASE gate."""
import argparse
import hashlib
import json
from pathlib import Path
from scripts.aase_gate import report as validate_report

SEVERITY = {"minor","moderate","serious","critical"}

def normalize(raw, scope, commit, *, completed):
    if completed is not True:
        raise ValueError("scan completion not established")
    if not isinstance(raw,dict) or not isinstance(raw.get("testEngine"),dict):
        raise ValueError("missing axe metadata")
    engine = raw["testEngine"]
    if engine.get("name") != "axe-core" or not isinstance(engine.get("version"),str) or not engine["version"]:
        raise ValueError("invalid axe engine")
    findings, incomplete = [], []
    for group, output in (("violations",findings),("incomplete",incomplete)):
        if not isinstance(raw.get(group),list):
            raise ValueError("missing axe "+group)
        for rule in raw[group]:
            if not isinstance(rule,dict) or not isinstance(rule.get("id"),str) or not rule["id"] or not isinstance(rule.get("nodes"),list) or not rule["nodes"]:
                raise ValueError("invalid axe rule")
            for node in rule["nodes"]:
                if not isinstance(node,dict) or not isinstance(node.get("target"),list) or not node["target"]:
                    raise ValueError("missing node target")
                severity = node.get("impact") or rule.get("impact")
                if group == "violations" and severity not in SEVERITY:
                    raise ValueError("unknown impact")
                key = json.dumps([scope,rule["id"],node["target"]],sort_keys=True,separators=(",",":"))
                output.append(dict(fingerprint=hashlib.sha256(key.encode()).hexdigest(),severity=severity,rule=rule["id"]))
    result = dict(schema_version=1,scope=scope,commit=commit,tool="axe-core/"+engine["version"],
                  status="completed",findings=findings,incomplete=incomplete)
    validate_report(result)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--scope",required=True)
    p.add_argument("--commit",required=True)
    p.add_argument("--completed",action="store_true",help="assert only after verified scan success")
    a=p.parse_args()
    print(json.dumps(normalize(json.loads(a.input.read_text()),a.scope,a.commit,completed=a.completed),indent=2))
if __name__ == "__main__":
    main()
