# Federated architecture

```mermaid
flowchart TD
  H[Public governance hub .github] --> P[Versioned policy profiles and skills]
  H --> W[Opt-in reusable workflows]
  P --> L[Local repository configuration]
  W --> L
  L --> A[Profile-specific audit]
  A --> G[Baseline regression gate]
  G --> R[Risk-based PR review and remediation]
  R --> E[Evidence retained in originating repo]
  E --> F[Explicit public allowlist export]
  F --> M[Public Mission Control]
  E --> X[Private authorized review only]
```

## Boundaries
- Control plane: central policy, contracts, templates and released components. Existing local instructions take precedence where stricter.
- Execution plane: isolated project CI with explicit opt-in and pinned reviewed revisions. Untrusted PR content never grants privileges.
- Evidence plane: versioned JSON, no secrets or raw private data; artifacts retained in source repository.
- Presentation plane: public dashboard reads only reviewed public exports, never private API data or privileged tokens.
- Agent loop: detect, classify, propose, test, independently review as required, merge through GitHub, verify post-merge and retest. No automatic bypass.

Community health inheritance is separate from explicit workflow and agent distribution. Confirm inheritance in UI; no local clone should assume it exists.

## Inventory
Observed 88 accessible repositories (66 public, 22 private) at foundation planning; counts are not a claim that all are owned original work or active. Do not publish private inventory. Classify fork/ownership, archived status, last activity, profile and permissions from repository metadata before writes. Unknown metadata => review, not eligible. Start with eight prior project baselines; expand in small batches.
