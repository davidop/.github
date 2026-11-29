# AASE — product specification

Status: foundation / pre-1.0. Decisions approved 2026-11-29. All ten choices are D.

| ID | Decision | Acceptance |
|---|---|---|
| D01 | Portfolio inventory, classification, tailored policies, audits, CI and agents | Every accessible repository classified; exclude external forks, obsolete projects and unauthorized client work from writes |
| D02 | WCAG 2.2 AA target, EN 301 549 as applicable, cognitive, mobile, media and document accessibility; feasible AAA enhancements | Profile-specific criterion mapping and explicit limitations; no certification claim |
| D03 | Adaptive gates and managed debt | Reviewed baseline, new critical/serious findings block, scoped expiring exceptions, missing evidence cannot pass |
| D04 | Agent ecosystem, skills, Spec Kit/GSD, independent review | Six bounded roles, reproducible tests, explicit integration and evidence |
| D05 | Federated architecture | Versioned central components, local policies, drift detection and updates via PR |
| D06 | Mission Control | Dynamic inventory, real historical evidence, risk, remediation; public data allowlist |
| D07 | Risk-proportional autonomy | Low-risk reviewed changes with green CI; independent review for medium risk and existing requirements; human approval for high/critical risk |
| D08 | Zero Trust and FinOps | Least privilege, synthetic fixtures, bounded retries/concurrency, no incremental spend without authorization |
| D09 | International open-source reference | ES/EN portal, branding, adoption guide, examples, reproducible benchmarks, release and contribution process |
| D10 | Autonomous delivery to v1.0, ongoing maintenance | Verified milestones, progressive rollout and notifications only for verified deliverables or concrete blockers |

## Users and constraints
Maintainers, developers, accessibility reviewers and agent operators. No access to private customer data or recordings. No visibility changes, branch protection bypass or cloud provisioning without explicit approval. Protect independent review requirements, preserve existing workflows, use small PRs.

## Functional requirements
FR01 inventory: classify ownership, fork, archived, activity, profile, visibility and scope; unknown remains unknown. FR02 policy: local override or inherited statement with verification status. FR03 agent guidance: explicit provider-specific integration. FR04 audit: exact commit/tool/scope, coverage and incomplete findings. FR05 regression gate: compare comparable scope and fingerprints; expire exceptions; reject invalid or missing evidence. FR06 Mission Control: public allowlist only, private inventory stays local/authorized. FR07 remediation: issue, risk, PR, checks, review and retest. FR08 benchmark: pinned versions, equal tasks, raw synthetic data, limitations, cost/latency when measured. FR09 adoption: examples and versioned starter. FR10 maintenance: periodic drift and evidence review.

## Non-goals
Automatic compliance certification; automatic publication of private data; mandatory runtime scans for repos without runtime UI; enabling paid services; replacing manual evaluation.
