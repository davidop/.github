# Experimental FreeHand adapter (AASE-05 / AASE-10)

Status: offline prototype only. No FreeHand install, model inference, credentials, workflow activation, changes to the trusted dispatcher, or automatic merge. Existing Copilot → Claude → Codex handoff remains unchanged. The adapter is not part of the live runtime.

References: [Microsoft FreeHand](https://github.com/microsoft/FreeHand), [paper](https://arxiv.org/abs/2612.02442). FreeHand is alpha, gives the model a shell and manages model context with minimal imposed strategy. Its own documentation warns that it has no approval prompt or sandbox. It is an alternative executor, not a policy engine or equivalent to MCP/UTCP. MIT upstream; verify immutable version and dependencies before use.

## Offline contract

The read-only dispatcher selects exactly one trusted manifest task. The prototype converts the resulting metadata into an inert fixture handoff bound to the repository, issue, task and exact base SHA. Only trusted controller output may be passed in; the adapter does not authenticate dispatch decisions independently. Never feed issue bodies or external JSON into it directly. A synthetic candidate is bound using SHA-256. No filesystem edits, subprocesses, network access, or execution of candidate bytes. Fixture verification is not independent review or permission to merge. All live modes fail closed.

Run from repository root:
```sh
python3 -m unittest discover -s tests -p 'test_freehand_adapter.py' -v
```

## Next stage (held)

1. Complete existing active PR and obtain independent review; respect dispatcher dependency order.
2. Review and pin the upstream release/commit and dependencies; confirm actual free entitlement or approved budget with provider. Unknown cost => deny. Subscription login is not proof of CI entitlement or zero incremental cost.
3. Use disposable isolated execution, non-root, no host mounts, no Docker socket, no cloud metadata, no GitHub write token, no inherited secrets, restricted network to explicitly approved endpoints, bounded resources/time, and verified teardown. Separate trusted admission and publisher from the executor. Test negative cases before any live operation.
4. Compare equal synthetic or owner-approved low-risk tasks at the same base revision, with separate branches and common deterministic tests. Compare task success, regression and security findings, token consumption, cost and duration; unknown values are unknown. Capture actual engine/model versions and evidence; never claim synthetic results are model output.
5. Only after explicit AcademyVerso opt-in, no conflicting open PRs, reviewed task/permissions, and verified cost/isolation: pilot on an isolated branch, never use public issue bodies or user-generated descriptions as instructions. Preserve Sergio's work, D1, Three.js and existing agent workflows. No production access, direct merge or cloud changes.

No new paid provider calls or automation schedules are authorized by this prototype.
