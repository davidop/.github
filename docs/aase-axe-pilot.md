# Real axe pilot — public dashboard

Issue #4. The pilot runs real Chromium and axe against two pinned, previously audited public MCP vs UTCP dashboard revisions. It serves only HTML and a local diagram; benchmark data intentionally unavailable. Browser network is blocked except the loopback route. It validates source SHA, scanner completion, normalized findings and incomplete results. The gate must allow the fixed direction and reject the reverse direction if the real label finding is restored. No external inference or private data. Standard public runner, no uploaded artifacts or cache; results recorded in CI logs and summary.

Limitations: initial page only, no benchmark interaction or manual assistive technology coverage. Direct scanner versions pinned to match previous audit; resolved transitive dependencies listed in logs, immutable lockfile and dependency review required before broad rollout. No universal WCAG claims. Do not close #4 before real CI logs confirm both directions.
