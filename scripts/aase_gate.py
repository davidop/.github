"""Reference regression gate; normalized synthetic reports, no network."""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

RANK = {"minor": 1, "moderate": 2, "serious": 3, "critical": 4}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def string(value):
    return isinstance(value, str) and bool(value.strip())

def report(value):
    require(isinstance(value, dict), "report must be an object")
    require(type(value.get("schema_version")) is int and value["schema_version"] == 1, "unsupported schema")
    require(string(value.get("scope")) and string(value.get("tool")), "missing scope/tool")
    require(isinstance(value.get("commit"), str) and re.fullmatch(r"[0-9a-f]{40}", value["commit"]), "invalid commit")
    require(value.get("status") == "completed", "scan not completed")
    require(isinstance(value.get("findings"), list), "missing findings")
    result = {}
    for item in value["findings"]:
        require(isinstance(item, dict), "invalid finding")
        key = item.get("fingerprint")
        severity = item.get("severity")
        require(string(key) and isinstance(severity, str) and severity in RANK, "invalid finding")
        require(key not in result, "duplicate finding")
        result[key] = RANK[severity]
    return result

def compare(baseline, current, exceptions, as_of):
    old, new = report(baseline), report(current)
    require(baseline["scope"] == current["scope"] and baseline["tool"] == current["tool"], "incomparable scope/tool")
    require(isinstance(exceptions, list), "exceptions must be an array")
    waived = set()
    seen = set()
    for entry in exceptions:
        require(isinstance(entry, dict), "invalid exception")
        key = entry.get("fingerprint")
        require(all(string(entry.get(field)) for field in ("fingerprint", "scope", "owner", "rationale", "expires")), "incomplete exception")
        require(entry["scope"] == current["scope"], "exception scope mismatch")
        require(key not in seen, "duplicate exception")
        seen.add(key)
        expiry = dt.date.fromisoformat(entry["expires"])
        if expiry > as_of:
            waived.add(key)
    regressions = sorted(key for key, rank in new.items() if rank >= 3 and rank > old.get(key, 0))
    return {"blocked": [key for key in regressions if key not in waived],
            "waived": [key for key in regressions if key in waived],
            "existing_debt": sorted(key for key, rank in new.items() if rank >= 3 and old.get(key, 0) >= rank)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "current", "exceptions"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--as-of", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
    args = parser.parse_args()
    try:
        values = [json.loads(path.read_text(encoding="utf-8")) for path in (args.baseline, args.current, args.exceptions)]
        result = compare(*values, dt.date.fromisoformat(args.as_of))
        print(json.dumps(result, sort_keys=True))
        return 1 if result["blocked"] else 0
    except (ValueError, OSError, TypeError) as error:
        print(json.dumps({"error": str(error)}))
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
