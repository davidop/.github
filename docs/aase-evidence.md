# Evidence and adaptive gate (prototype)

The Python reference gate compares two normalized JSON reports with identical scope. Run:

```sh
python3 scripts/aase_gate.py --baseline examples/aase/baseline.json --current examples/aase/current.json --exceptions examples/aase/exceptions.json --as-of 2026-11-29
python3 -m unittest discover -s tests -v
```

Each report requires schema_version=1, nonempty scope, a 40-hex commit, tool version, status=completed and findings (each with fingerprint and severity). Findings must have unique fingerprints. A fingerprint is a stable identifier derived by the adapter from route, rule, target and normalized context; adapters must retain comparable scope/tool version. Critical or serious new findings, including severity escalation from moderate/minor, block unless a matching reviewed exception has a future expiration, owner and rationale. Unchanged debt remains recorded. Missing/invalid reports, mismatched scope/tool or duplicate IDs fail closed. Exception file is an array; only use it from reviewed trusted policy, not from untrusted PRs. As-of date is passed by the caller or current UTC date.

The current reference is a prototype using synthetic fixtures, not a deployed gate or an axe adapter. A production caller must obtain the baseline and exceptions from trusted base revision, run the scanner in the same scope, and separately record incomplete/manual findings. Empty findings do not establish conformance. A missing runtime check cannot be reported as zero violations.
