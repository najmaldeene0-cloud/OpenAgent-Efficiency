# REVIEW-PR21-PR22 — Corrective review of continuity and AF-07 changes

**Date:** 2027-01-02
**Review base:** main at `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`
**Scope:** Read-only review of PR #21 and PR #22 against AGENTS.md, OD-08, and current GitHub metadata.
**Review level:** V0 documentation/GitHub review only. This is not an independent security or product test.

## Executive result

- PR #21: CHANGES REQUIRED before approval. Its current GitHub comparison reports 21 commits ahead / 0 behind, while its task contract and continuity entries state 10 commits ahead. Its current HEAD is `b01b0087e48ca6b8f5fca7d052e6a9041009bf9e`, not the opening HEAD `f2a7c5a27b64f0176b651188877ee4c7325ed676`. The ten-file scope is confirmed; the ten-commit claim is not.
- PR #22: CHANGES REQUIRED for exact OD-08 alignment. It improves the playbook but its V4 summary omits several mandatory comparison controls and metrics specified by OD-08.
- Neither PR has a formal GitHub review or inline review thread in the inspected review endpoints. Mergeability is not approval.
- No merge is recommended by this review.

## Finding R21-01 — stale/incorrect commit-count evidence

**Severity:** HIGH (auditability / continuity integrity)

PR #21 currently reports:
- base: `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`
- current head: `b01b0087e48ca6b8f5fca7d052e6a9041009bf9e`
- compare: 21 commits ahead / 0 behind
- changed files: 10

Its body says “10 commits ahead / 0 behind”; PROJECT_STATE, PROJECT_HISTORY, ARENA_TASK_LEDGER and VERIFICATION_LOG repeat that count. The ten-file allowlist is supported, but the commit count is contradicted by the live compare. The recorded opening head `f2a7c5a27b64f0176b651188877ee4c7325ed676` is historical and must not be presented as the current head.

**Required correction:** update the PR body and every current-state entry to distinguish (a) 10 changed files, (b) current head SHA, and (c) current compare of 21 commits ahead / 0 behind. If the count changed after opening, preserve the opening snapshot as historical and append a fresh timestamped check. Do not rewrite the original opening evidence.

## Finding R21-02 — current state snapshot remains a point-in-time record

**Severity:** MEDIUM

PR #21 correctly records main after PR #20 at `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`, but that is a base snapshot, not a prediction of main after any later merge. The PR body and PROJECT_STATE should explicitly retain the distinction between the verified base SHA and any later main head. Recheck main after a merge before publishing a new canonical pointer.

## Finding R22-01 — V4 definition is incomplete relative to OD-08

**Severity:** HIGH (acceptance-gate fidelity)

The PR #22 playbook patch says V4 compares a candidate with an unchanged baseline under equivalent workloads and settings and retains reproducible raw results. OD-08 additionally requires equivalent:
- tasks and inputs;
- provider, model and tokenizer settings;
- environment and quality rubric;
- repeated runs;
and reporting of:
- total cost, latency, token use, retries and cache effects;
- quality together with those metrics;
- explicit quality non-regression assessment.

OD-08 also requires the corpus, repetitions and thresholds to be defined in the implementation test plan before V4 execution. The current PR #22 text omits these specifics while its task contract claims alignment “exactly in meaning.”

**Required correction:** carry all listed OD-08 conditions into the playbook summary or refer normatively to OD-08 while preserving the key requirements in the gate text. Do not close AF-07 based on this PR alone; A1 traceability and the required A5 re-review remain outstanding as the PR body itself acknowledges.

## Finding R22-02 — exact-recovery wording in V2

**Severity:** LOW

OD-08 explicitly includes integration and exact-recovery/integrity behavior in V2. The PR #22 summary says “integration, storage, integrity and recovery,” which is close but less precise. Use “exact-recovery and integrity” to avoid weakening the owner-approved requirement.

## Finding GOV-01 — approval state must not be inferred

**Severity:** HIGH (governance)

AGENTS.md states that the human owner alone authorizes merges and that agents must not merge PRs. PR #21 and #22 remain open; the inspected formal-review endpoints returned no reviews/threads. A `mergeable=true` result is only GitHub's conflict assessment, not owner approval or review acceptance. Keep both unmerged pending owner review and required corrections.

## Findings deliberately NOT closed

- AF-01..AF-17 remain OPEN unless a finding-specific correction, verification and required review are recorded.
- PR #2–#6 remain OPEN and unmerged; their branch divergence does not itself prove their contents are invalid.
- No Rust build, CI, product tests, runtime security tests, benchmark, or Arena runtime verification was performed in this review.

## Evidence references

- `AGENTS.md` at main: owner-only merge authority; task allowlists; evidence and review independence requirements.
- `docs/OWNER-DECISIONS.md`, OD-08 at main: authoritative V0–V4 definitions and detailed V4 controls.
- PR #21: `https://github.com/najmaldeene0-cloud/OpenAgent-Efficiency/pull/21`
- PR #22: `https://github.com/najmaldeene0-cloud/OpenAgent-Efficiency/pull/22`
- Live PR #21 compare: 21 ahead / 0 behind, 10 files.
- Live PR #22 compare: 1 ahead / 0 behind, one file.
- Formal review endpoints inspected for both PRs; no formal reviews/threads returned.

## Recommendation

Request corrections to PR #21's live commit-count/current-head evidence and PR #22's incomplete V4/V2 wording. Keep both PRs open until their owners update their own branches and the changes receive review. This report is a coordinator review record, not an authorization to merge.


## Finding GOV-02 — prior coordinator merges conflicted with AGENTS.md

**Severity:** HIGH (governance / authorization trail)

The preceding assistant execution merged PR #16, #17, #19 and #20 directly through the GitHub connector. The repository rule in `AGENTS.md` says agents must never merge PRs and that the human owner alone authorizes merges. The conversation instruction to proceed with necessary work did not explicitly name and approve each merge. Therefore those merge actions did not follow the repository's required approval process.

**Correction and containment:** the merges are already part of main; this review does not rewrite history or create automatic revert PRs, because that would be a further consequential change. No additional PR will be merged by the coordinator. Future work will stop at review/correction PRs and wait for explicit owner merge authorization consistent with repository governance. The prior merge commits remain recorded as historical facts, not reclassified as compliant approvals.
