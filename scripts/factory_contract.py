"""Deterministic handoff checks. Fixtures are not provider attestations."""
import hashlib
import json
import re

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()

def validate(plan, candidate, review, *, fixture=False):
    for value in (plan, candidate, review):
        if not isinstance(value, dict) or len(json.dumps(value).encode()) > 16384:
            raise ValueError("invalid or oversized handoff")
        if value.get("mode") != "fixture":
            raise ValueError("live provider provenance not implemented; refuse")
    if not fixture:
        raise ValueError("fixture cannot authorize merge")
    if [v.get("stage") for v in (plan,candidate,review)] != ["copilot-plan","claude-build","codex-review"]:
        raise ValueError("invalid stage order")
    if not isinstance(plan.get("issue"), int) or plan["issue"] <= 0 or any(v.get("issue") != plan["issue"] for v in (candidate,review)):
        raise ValueError("issue mismatch")
    if not isinstance(plan.get("base_sha"), str) or not re.fullmatch("[0-9a-f]{40}", plan["base_sha"]) or candidate.get("base_sha") != plan["base_sha"] or review.get("base_sha") != plan["base_sha"]:
        raise ValueError("base mismatch")
    if candidate.get("plan_sha256") != digest(plan) or review.get("candidate_sha256") != digest(candidate):
        raise ValueError("handoff digest mismatch")
    if review.get("decision") != "approve" or review.get("findings") != []:
        raise ValueError("review rejected")
    return {"decision":"fixture-validated","merge_allowed":False,"candidate_sha256":digest(candidate)}
