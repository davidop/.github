"""Read-only dispatcher. Never execute issue text or invoke an agent."""
import json
import os
import subprocess
from pathlib import Path

def select(manifest, issues, pulls):
    if manifest.get("schema") != 1:
        raise ValueError("unsupported backlog schema")
    by_number = {i["number"]: i for i in issues if not i.get("pull_request")}
    tasks = manifest["tasks"]
    if len({t["issue"] for t in tasks}) != len(tasks):
        raise ValueError("duplicate issue")
    if any(p.get("state") == "open" for p in pulls):
        return {"status": "held", "reason": "open PR must be reviewed before next task"}
    completed = set()
    for task in tasks:
        number = task["issue"]
        item = by_number.get(number)
        if not item or item.get("title") != task["title"] or (item.get("user") or {}).get("login") != manifest["owner"]:
            return {"status": "held", "reason": "missing or untrusted backlog metadata", "issue": number}
        if item.get("state") == "closed" and item.get("state_reason") == "completed":
            completed.add(number)
        elif item.get("state") != "open":
            return {"status": "held", "reason": "task closed without completion", "issue": number}
    for task in tasks:
        if task["issue"] not in completed and set(task["depends"]) <= completed:
            return {"status": "selected", "issue": task["issue"], "id": task["id"],
                    "execution": "held-until-provider-budget-and-runtime-verified"}
    return {"status": "complete" if len(completed) == len(tasks) else "held",
            "reason": "backlog exhausted or dependencies unresolved"}

def api(repo, endpoint):
    raw = subprocess.check_output(["gh", "api", "--paginate", "--slurp",
                                   f"repos/{repo}/{endpoint}"], text=True, timeout=60)
    return [item for page in json.loads(raw) for item in page]

def main():
    manifest = json.loads(Path("factory/backlog.json").read_text())
    repo = os.environ["GITHUB_REPOSITORY"]
    if repo != manifest["repository"]:
        raise ValueError("repository mismatch")
    decision = select(manifest, api(repo, "issues?state=all&per_page=100"),
                      api(repo, "pulls?state=open&per_page=100"))
    print(json.dumps(decision, sort_keys=True))
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
        summary.write("### AASE factory admission (read-only)\n\n")
        summary.write("```json\n" + json.dumps(decision, indent=2) + "\n```\n")
    # Never execute the selected task from this job.
if __name__ == "__main__":
    main()
