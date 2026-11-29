# Accessibility by Design — engineering standard

## Applicability
All owned active projects. Project-specific policies override the default. Do not copy private repository names, URLs, audit output, credentials or customer information into this public repository. Existing workflows and contribution rules are preserved.

## Definition of done
- Define accessible user journeys and applicable WCAG 2.2 criteria before implementation.
- Prefer native semantics; support keyboard navigation, focus visibility and ordering, text resizing, non-color cues, accessible names, text alternatives, and reduced motion.
- Use project-appropriate automated checks: Playwright/axe for rendered web routes, Compose semantics and Android accessibility tooling for native apps, semantic output tests for CLI, and caption/transcript checks for media.
- Manual verification: keyboard, screen reader, contrast, zoom/reflow, dynamic announcements, and relevant task completion. Record device, software version, commit and scope.
- Record severity, reproducibility, issue, remediation and retest. Never infer conformance from a green CI run.
- Start with a measured baseline; introduce regression gates only after reviewing findings and coverage. Critical defects require explicit disposition before release.
- Keep CI least privilege, time bounded, synthetic-data-only; do not send private content to external services.

## Agent integration
Use [agent guidance](agent-accessibility.md) as a reference and explicitly include or link it in project AGENTS.md and Copilot instructions. GitHub does not automatically inherit those files as community health files.

## Reusable CI
The workflow `.github/workflows/accessibility-policy.yml` is an opt-in reusable policy structure check. A caller must explicitly reference a reviewed commit SHA from this repository. It validates a local statement when present; inherited statements are not copied into clones. Set `require_local_statement: true` only for projects that require a project-specific statement. It does not run axe, enforce branch protection, certify conformance or automatically modify other repositories.

## Evidence and rollout
Use a per-project audit register and issue tracker. Verify whether each repository has a local statement, inherited policy, applicable runtime checks, manual tests and a reviewed PR. Review active projects first; leave archives and third-party forks untouched. Do not publish private inventory in this public repository.
