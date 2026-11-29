# Security, privacy and cost

- Minimum permissions: read-only CI by default; separate approved PR writer; no long-lived credentials in source or browser. Never run untrusted code under privileged pull_request_target.
- Pin dependencies/actions to reviewed immutable versions before broad rollout; verify licenses and provenance; keep workflow changes isolated.
- Default zero additional spend; no cloud provisioning, paid agents, model calls or credits without authorized budget. Track actual cost if available; missing is unknown.
- Dry-run inventory and drift; explicit allowlist, one concurrent change per repo, small batches, at most two retries per failed task, circuit breaker on repeated failure or access errors. Stop when budget is unknown for a potentially billable operation.
- Risk: low documentation fixes may merge after CI and repository rules; medium changes require independent review; high functional, privacy, security or compliance claims require human approval. Never bypass required reviews or protections.
- Public exports contain only explicitly approved public repository evidence. No private names, logs, URLs, credentials or customer information. Synthetic fixtures only.
