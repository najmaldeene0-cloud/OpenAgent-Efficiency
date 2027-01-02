# TASK-001-FOLLOWUP-04 — A1/A3 reconciliation corrections

- **Owner / executor:** ChatGPT coordinator (documentation-only; no Arena runtime access is assumed).
- **Status:** OWNER-AUTHORIZED INTEGRATION TASK — implementation in progress.
- **Authorization:** Owner instruction on 2027-01-02: “اي شيء يصب في مصلحة المشروع فعمله”. This authorizes bounded project-beneficial work under the repository safeguards; it does not authorize merging, closing PRs, changing owner decisions, or modifying `main`.
- **Base:** Explicit integration branch `agent/chatgpt/a1-reconciliation-20270102`, created from `agent/chatgpt/task-001-followup-03-clean-base`; that branch is based directly on current `main` SHA `b51d2c319e528867600d1e87615f876406a7e31d` (compare: 4 ahead / 0 behind; three A1 documents only).
- **Dependencies:** Existing A1 material in open PR #2 and A3 material in open PR #4 are read-only inputs. A5's reported review is a finding source, not proof; each relevant finding must be checked against the actual text. Do not modify PR #2, PR #4, or PR #6 branches.
- **Context:** A5 reported conflicting A1↔A3 relation labels, a reverse-index mismatch for U-13, missing explicit SPLIT notation in the traceability matrix, and additional documentary issues. Previous independent source checks confirmed the principal mapping inconsistencies. AF-02 remains OPEN until evidence and independent review support closure.

## Objective

Correct the bounded A1/A3 reconciliation defects in the three A1 documents while preserving the approved canonical A1 gates U-01..U-15, A3 identifiers A3-U-01..A3-U-10, OD-01..OD-10, and the distinction between requirements, proposals, and unresolved questions. Make relation labels semantically consistent and explain split/partial/subset mappings without overstating equivalence.

## Allowed paths

1. `TASKS/TASK-001-FOLLOWUP-04-a1-reconciliation.md` (this contract).
2. `docs/MVP_FOUNDATION_SPEC.md`.
3. `docs/REQUIREMENTS_TRACEABILITY.md`.
4. `reports/discovery/A1-requirements-map.md`.

No other path may be changed in this task. If evidence shows another path is necessary, stop and request a separately scoped task.

## Forbidden paths and actions

- `main`, PR #2 branch, PR #4 branch, PR #6 branch, and all other branches.
- `docs/OWNER-DECISIONS.md` and all OD-01..OD-10 decisions.
- A3 source reports, A5 report/branch, other agent-owned files, project state/history/verification logs, Arena ledgers, workflows, settings, secrets, and product source.
- No PR creation, merge, close, rebase, force-push, branch deletion, or issue closure.
- Do not claim full V0, Arena validation, build, runtime, security, or V1–V4 tests unless actually run.

## Required corrections

- Define relation terms precisely: EQUIVALENT requires matching scope in both directions; SUBSET means A3 is narrower than the canonical A1 gate; PARTIAL means overlap without full coverage; SPLIT means one A3 item is decomposed across multiple canonical A1 gates; RELATED means thematic relation without equivalence; NONE means no mapping.
- Reconcile all A3-U-01..A3-U-10 mappings consistently across the three files. Check every proposed label against the actual A3 and A1 wording; do not copy earlier suggested labels blindly.
- Correct the U-13 reverse index so it describes only the actual A3 test-command cross-reference, without implying that A3-U-09's primary scope is equivalent to U-13.
- Mark A3-U-03 as SPLIT in all relevant matrices, including the traceability document.
- Correct any demonstrably inaccurate branch/history or blob-identity statements within these three files, using exact verified facts. Do not conceal historical deviations.
- Fix omissions or contradictions within the three allowed files only where the underlying source supports the correction. Otherwise record the limitation rather than inventing a requirement.
- Keep AF-02 OPEN; do not claim that the full A5 report has been addressed if findings outside this allowlist remain.

## Acceptance criteria

1. Each A3 item has one coherent, justified mapping record across the relevant A1 tables.
2. No EQUIVALENT/1:1 claim remains where scopes are merely overlapping or one-sided.
3. U-13 reverse-index wording accurately identifies the test-command cross-reference and preserves the distinct primary mapping.
4. A3-U-03 is explicitly SPLIT in the specification, traceability matrix, and discovery map.
5. Canonical A1 gate IDs and A3 IDs are unchanged; no new top-level gate is invented.
6. Cross-document labels, counts, and descriptions agree.
7. All relative links in the changed files resolve against the integration branch tree; Markdown structure and tables are checked.
8. The diff is limited to the four allowed paths; no PR is opened and no merge is performed.
9. AF-02 and any out-of-scope A5 findings remain open/not verified.

## Verification plan

- Inspect source text for all referenced A1/A3 items and every affected mapping.
- Run focused programmatic checks for ID counts, relation consistency, reverse-index consistency, and required identifiers.
- Run `git diff --check` and a repository-wide Markdown relative-link check only if a working repository checkout is available; otherwise mark those checks NOT RUN and do not substitute a partial check.
- Re-read every changed file from GitHub after writing and compare its blob SHA / commit history.
- Record exact commands, environment, and exit codes only for commands actually run.

## Evidence required

- Exact integration branch and base SHA.
- Commit SHA(s), changed paths, and before/after blob SHAs.
- Mapping table of A3 IDs to canonical A1 gates and relation classifications.
- Exact checks actually run and their results; list all NOT RUN checks.
- Explicit confirmation that PR #2, PR #4, PR #6 and `main` were not modified.
- Independent A5 re-review is required before treating AF-02 as resolved; this task cannot self-certify that review.

## Risks and stop conditions

- The source PRs are unmerged and diverged from main; this is an explicitly authorized integration branch, not a merge or acceptance of those PRs.
- If an exact mapping cannot be supported by source wording, preserve ambiguity and stop short of equivalence.
- Stop if a required correction falls outside the allowlist, if file ownership conflicts emerge, or if the current main/base assumptions change materially.
- This task ends at a reviewable documentation branch. Owner-only merge authority remains unchanged.
