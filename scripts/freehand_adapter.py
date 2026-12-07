"""FreeHand experimental handoff: offline only, no provider execution."""
import hashlib
import json
import re

SCHEMA = 1
ENGINE = "freehand"
SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")
TASK_ID = re.compile(r"AASE-[0-9]{2}")

def plan(admission, repository, base_sha, mode="fixture"):
    """Translate the trusted dispatcher's decision into an inert handoff."""
    if mode != "fixture":
        raise ValueError("live execution disabled: isolation and budget unverified")
    if repository != "davidop/.github" or not isinstance(base_sha, str) or not SHA.fullmatch(base_sha):
        raise ValueError("invalid repository or base revision")
    if admission.get("status") != "selected" or admission.get("execution") != "held-until-provider-budget-and-runtime-verified":
        raise ValueError("trusted admission required")
    issue, task = admission.get("issue"), admission.get("id")
    if type(issue) is not int or issue < 1 or not isinstance(task, str) or not TASK_ID.fullmatch(task):
        raise ValueError("invalid task identity")
    return {"schema": SCHEMA, "engine": ENGINE, "mode": mode,
            "repository": repository, "base_sha": base_sha,
            "issue": issue, "task": task, "execution_allowed": False,
            "merge_allowed": False, "provider_calls": 0,
            "reason": "fixture only; live runtime not verified"}

def handoff_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def candidate(handoff, synthetic_patch):
    """Bind fixture bytes to exact handoff; NEVER execute/apply the patch."""
    expected = plan({"status": "selected", "execution": "held-until-provider-budget-and-runtime-verified",
                     "issue": handoff.get("issue"), "id": handoff.get("task")},
                    handoff.get("repository"), handoff.get("base_sha"), handoff.get("mode"))
    if handoff != expected or not isinstance(synthetic_patch, bytes) or not synthetic_patch or len(synthetic_patch) > 65536:
        raise ValueError("invalid fixture")
    return {"schema": SCHEMA, "engine": ENGINE, "mode": "fixture",
            "handoff_sha256": handoff_digest(handoff),
            "patch_sha256": hashlib.sha256(synthetic_patch).hexdigest(),
            "bytes": len(synthetic_patch), "execution_allowed": False,
            "merge_allowed": False, "provider_calls": 0,
            "evidence": "synthetic fixture, not model output"}

def verify(handoff, result, synthetic_patch):
    """Fail closed on tampering, live claims, or attempts at promotion."""
    if result != candidate(handoff, synthetic_patch):
        raise ValueError("invalid or tampered fixture result")
    return {"status": "fixture-verified", "merge_allowed": False,
            "execution_allowed": False, "provider_calls": 0}
