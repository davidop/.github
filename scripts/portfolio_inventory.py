"""Fail-closed portfolio classification; no network or publication."""
import datetime
import json
import sys

def classify(repo, owner, as_of):
    name = repo.get("full_name") or repo.get("repository_full_name")
    repo_owner = repo.get("owner")
    login = repo_owner.get("login") if isinstance(repo_owner, dict) else None
    if login and login != owner:
        return "exclude-owner"
    if repo.get("archived") is True:
        return "exclude-archived"
    if repo.get("fork") is True:
        return "exclude-fork"
    if repo.get("scope") in ("client", "obsolete", "unauthorized"):
        return "exclude-scope"
    if (login != owner or not isinstance(name, str) or
        not name.startswith(owner + "/") or repo.get("archived") is not False
        or repo.get("fork") is not False or repo.get("scope") != "personal"
        or repo.get("visibility") not in ("public", "private", "internal")):
        return "review"
    try:
        pushed = datetime.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
        age = as_of - pushed
    except (KeyError, TypeError, ValueError, AttributeError):
        return "review"
    if age < datetime.timedelta(0) or age > datetime.timedelta(days=365):
        return "review"
    return "candidate"  # not write authorization

def public_export(repos, owner, as_of, allowlist):
    if isinstance(allowlist, str):
        raise TypeError("allowlist must not be a string")
    return sorted({r.get("full_name") or r.get("repository_full_name")
                   for r in repos if r.get("visibility") == "public"
                   and classify(r, owner, as_of) == "candidate"
                   and (r.get("full_name") or r.get("repository_full_name")) in allowlist})

def main():
    data = json.load(sys.stdin)
    as_of = datetime.datetime.fromisoformat(data["as_of"].replace("Z", "+00:00"))
    counts = {}
    for repo in data["repositories"]:
        status = classify(repo, data["owner"], as_of)
        counts[status] = counts.get(status, 0) + 1
    # Default output deliberately contains no repository names.
    print(json.dumps(counts, sort_keys=True))

if __name__ == "__main__":
    main()
