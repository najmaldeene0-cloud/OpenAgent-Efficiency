# TASK-001-FOLLOWUP-05 — Project memory closeout for A1 reconciliation

- **Owner / executor:** ChatGPT coordinator using direct GitHub source inspection and GitHub connector writes.
- **Status:** OWNER-AUTHORIZED DOCUMENTATION TASK — in progress.
- **Authorization:** Owner instruction on 2027-01-02: “اي شيء يصب في مصلحة المشروع فعمله”.
- **Base:** current main SHA b51d2c319e528867600d1e87615f876406a7e31d.
- **Dependency:** TASK-001-FOLLOWUP-04 branch agent/chatgpt/a1-reconciliation-20270102, whose current head at task start was 2a71b492de758605deb3c5634090146414dfae29. This memory task records it as an unmerged proposal, not accepted main state.
- **Discovery:** GitHub shows PR #21 and PR #25 are merged, with merge commits ab573f376516b028a0b8a1b0124d237717c5f8bb and b51d2c319e528867600d1e87615f876406a7e31d respectively. PROJECT_STATE.md and several continuity records still described both as open. PR #24 currently owns docs/ISSUES_SOLUTIONS.md and ARENA_INTEGRATION_LOG.md; those paths are excluded to avoid overlap.

## Objective

Synchronize the project continuity records with live GitHub state, record the bounded A1 reconciliation task and its evidence, and explicitly preserve the remaining review boundary.

## Allowed paths

1. TASKS/TASK-001-FOLLOWUP-05-memory-closeout.md (this contract).
2. docs/PROJECT_STATE.md
3. docs/PROJECT_HISTORY.md
4. docs/VERIFICATION_LOG.md
5. reports/arena-operations/ARENA_ACTIVITY_LOG.md
6. reports/arena-operations/ARENA_TASK_LEDGER.md
7. reports/arena-operations/ARENA_EVIDENCE_INDEX.md
8. reports/arena-operations/ARENA_REVIEW_LEDGER.md

## Forbidden paths and actions

- main; PR #2/#3/#4/#5/#6 branches; PR #21/#22/#23/#24/#25 branches.
- docs/ISSUES_SOLUTIONS.md and reports/arena-operations/ARENA_INTEGRATION_LOG.md (owned by open PR #24).
- All product code, owner decisions, A1/A3 source branches, Arena prompts/environment records (no Arena session occurred), workflows/settings/secrets, and all paths outside the allowlist.
- No merge, close, rebase, force-push, branch deletion, or issue closure. A single PR may be opened after verification solely to submit this completed memory task for owner review; this does not authorize merge.
- Do not state AF-02 is resolved; no independent A5 re-review has occurred.

## Expected outputs

- Corrected current PROJECT_STATE top-level fields and an appended authoritative live snapshot.
- Append-only history and activity entries for the A1 correction and memory synchronization.
- Verification entry for focused checks only, with explicit NOT RUN boundaries.
- Task ledger entry with exact branch/base/head and no PR yet.
- Evidence index entry linking exact commits, changed paths and verification scope.
- Review ledger entry identifying the coordinator self-check as non-independent and A5 re-review as pending.

## Acceptance criteria

1. Current main SHA and PR states match live GitHub metadata.
2. PR #21 and #25 are marked merged; PR #22–#24 and PR #2–#6 remain open/unmerged at the checked heads.
3. PR ahead/behind counts are from direct comparisons to current main, not copied stale snapshots.
4. The A1 correction branch is recorded as separate and unmerged; its exact head and four-file scope are stated.
5. AF-01..AF-17 remain OPEN unless direct evidence proves otherwise; AF-02 specifically remains OPEN pending independent A5 re-review.
6. No record claims Arena execution, build, CI, product, runtime security, or benchmark tests occurred.
7. Only the eight allowed paths change; main and all existing PR branches remain untouched. A single PR for this task may be opened for owner review; no merge is authorized.

## Verification plan

- Re-read main ref, PR metadata, and branch comparisons directly from GitHub.
- Re-read every updated record from GitHub after writes.
- Compare the memory branch against main and verify the exact changed-path set.
- Use only exact commit SHAs and evidence available at the time of this task.

## Risks and stop conditions

- PR #24 owns two excluded paths; do not update them.
- A1 reconciliation branch is not merged and must remain labelled as a proposal.
- If GitHub state changes during this task, refresh metadata and correct the snapshot before completion.
- This task records continuity only; it cannot approve, merge, close, or independently review the A1 correction.
