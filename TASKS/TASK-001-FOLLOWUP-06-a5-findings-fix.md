# TASK-001-FOLLOWUP-06 — A5 reconciliation findings and regression guard

- **Task ID:** TASK-001-FOLLOWUP-06
- **Owner / executor:** ChatGPT coordinator; Arena execution is not assumed or claimed.
- **Status:** CONTRACT CREATED — implementation not started.
- **Owner authorization:** The owner authorized project-beneficial work on 2027-01-02 (“أنا موافق على أي شيء يصب في مصلحة المشروع”). This permits this bounded, isolated follow-up under repository safeguards; it does not authorize merge, PR closure, changes to owner decisions, or writes to `main`.
- **Branch:** `agent/chatgpt/task-001-followup-06-a5-findings-fix-20270102`
- **Base:** `2a71b492de758605deb3c5634090146414dfae29` — explicit integration continuation from TASK-001-FOLLOWUP-04. This base is 12 commits ahead / 0 behind live `main` `b51d2c319e528867600d1e87615f876406a7e31d`; it is not a claim that those 12 commits are merged or accepted.
- **Live ownership snapshot checked:** PR #2 OPEN at `96dceebed524e15ee5e365231bf366eb679e1c9a`, owning the same three A1 document paths as source material; PR #29 OPEN at `a4a910df08c3ceb639de80e64ec37d28c234a165`, owning memory/continuity paths. Neither PR branch is to be modified.
- **Dependency:** TASK-001-FOLLOWUP-04 integration commit `2a71b492de758605deb3c5634090146414dfae29`; A3 source in PR #4 remains read-only. A5's supplied report is a lead, not proof; independently re-check each finding against source text.
- **Reason for integration base:** The correction requires continuing the already owner-authorized A1/A3 reconciliation snapshot. Do not transplant changes to `main`, PR #2, PR #4, or PR #29.

## Objective

Resolve the independently reported A5 re-review findings NF-01 through NF-04 and the relevant low-severity consistency defects, while preserving the approved A1 gate IDs, A3 requirement IDs, OD-01..OD-10, and the distinction between documentary correction and verified implementation. Add a deterministic regression guard so a reverse index cannot label a SUBSET mapping as 1:1/EQUIVALENT.

## Context and verified starting facts

- The prior reconciliation commit is `2a71b492de758605deb3c5634090146414dfae29`.
- The prior task's four-file change set is 12 ahead / 0 behind current `main` at the check recorded when this contract was created.
- NF-01 was directly confirmed: the specification reverse index labels U-04 and U-05 as 1:1 while the corresponding mapping table classifies their A3 relationships as SUBSET.
- NF-02 needs correction only after exact graph/hash claims are independently reproducible. Do not copy the A5 report's ahead/behind numbers; query GitHub compare for the exact refs and state the comparison method. A short or malformed SHA must not be presented as a full object ID.
- NF-03 is a traceability gap, not proof that the underlying limitation text is wholly absent. Inspect OD-02, the canonical requirement, A3 source and gate matrix; link the mandatory limitation to the correct existing gate(s), without inventing a new top-level gate.
- NF-04: define every relation/status term actually used, including GAP and NEW SUB-QUESTION, or replace usages with already defined terms where semantically correct.
- AF-02 remains OPEN/BLOCKER until the required independent review and evidence support closure.

## Allowed paths (exclusive ownership for this task)

1. `TASKS/TASK-001-FOLLOWUP-06-a5-findings-fix.md` — this contract.
2. `docs/MVP_FOUNDATION_SPEC.md`
3. `docs/REQUIREMENTS_TRACEABILITY.md`
4. `reports/discovery/A1-requirements-map.md`
5. `scripts/validate_a1_a3_traceability.py` — new standard-library-only regression checker; no dependency additions.

The three A1 documents are treated as inputs from PR #2 and the prior integration branch, but this task's writes are isolated to this new branch. Do not update PR #2's branch.

## Forbidden paths and actions

- `main`, PR #2 branch `arena/907d5a0e-openagent-efficiency`, PR #4 branch `arena/1746d88f-openagent-efficiency`, PR #29 branch `agent/chatgpt/a1-reconciliation-memory-20270102`, and every other existing task branch.
- `docs/OWNER-DECISIONS.md`, A3 source reports, A5 source/review artifacts, all memory/continuity logs and Arena ledgers, product source, workflows, repository settings, secrets.
- No PR creation, merge, close, rebase, force-push, branch deletion, issue closure, dependency installation, or changes to public interfaces.
- No claims of Arena execution, independent review, V1–V4, product build/runtime/security validation, or AF-02 closure unless supported by separate evidence.

## Required work

1. Re-read the exact A1/A3 source passages and all three target documents at this branch head before editing.
2. Fix NF-01 in every relevant forward and reverse index: SUBSET must never be rendered as 1:1 or EQUIVALENT. Ensure the relation and explanatory wording agree in all three documents.
3. Resolve NF-02 by checking the exact full commit IDs and GitHub compare direction. Correct inaccurate hash length, branch identity, ahead/behind counts and historical/current wording only where verified. If a claim cannot be reproduced, label it UNKNOWN/NOT VERIFIED or remove it; do not substitute guessed numbers.
4. Resolve NF-03 by explicitly tracing OD-02's mandatory limitation that secret detection/redaction is imperfect to the appropriate existing requirement/gate(s). Preserve the requirement that no system may promise perfect detection; do not create a new canonical top-level gate.
5. Resolve NF-04 by making the glossary cover every relation/status term used in the tables, including GAP and NEW SUB-QUESTION, with non-overlapping definitions and examples; alternatively normalize usages only if that does not erase meaning.
6. Review the relevant LOW findings: stale task/branch labels, incorrect section cross-references, unlabelled historical claims, reversed coverage direction, inaccurate headings, and missing PARTIAL/SPLIT boundary. Fix only verifiable issues within the allowlist.
7. Add `scripts/validate_a1_a3_traceability.py` using Python standard library only. It must fail non-zero when a mapping row classified SUBSET is represented as 1:1/EQUIVALENT in a reverse index, and check required canonical IDs / key cross-document invariants. Keep checks deterministic and explain limitations; do not build a fragile general Markdown parser if a narrowly scoped parser/assertion is sufficient.
8. Run the checker, syntax/compile check, `git diff --check`, Markdown link checks for changed files, and focused cross-document checks. Record exact commands and exit codes. If a local checkout or runtime is unavailable, mark the checks NOT RUN; do not claim them based on inspection alone.
9. Re-read all changed files from GitHub after commit and verify the exact commit, changed paths, and blob identities.

## Acceptance criteria

- No SUBSET mapping is represented as 1:1 or EQUIVALENT in any reverse index or summary.
- U-04/U-05 relation statements and reverse-index labels are mutually consistent.
- OD-02's imperfect-detection limitation is traceable to the correct existing canonical gate(s), with no invented gate ID.
- Every relation/status term used in the three documents is defined consistently; GAP and NEW SUB-QUESTION are either defined or removed/normalized without loss of meaning.
- All verified low-severity cross-reference and stale-label defects in scope are corrected; unverifiable historical statements are explicitly qualified.
- The regression checker fails on a deliberately introduced SUBSET/1:1 contradiction and passes on the corrected documents. Record how this negative test was performed.
- Canonical A1/A3 IDs and owner decisions remain unchanged.
- Diff contains only the five allowed paths; PR #2, PR #4, PR #29 and `main` remain untouched.
- AF-02 remains OPEN pending independent review and sufficient evidence.
- Completion report distinguishes PASS, FAIL, BLOCKED and NOT RUN and identifies the exact commit SHA.

## Test commands

Run from repository root where Python 3 is available:

- `python3 -m py_compile scripts/validate_a1_a3_traceability.py`
- `python3 scripts/validate_a1_a3_traceability.py`
- Negative regression test: run the checker against a temporary copied fixture with one SUBSET reverse-index label changed to 1:1; require non-zero exit, then discard the fixture. Do not modify tracked source for this test.
- `git diff --check`
- A deterministic Markdown relative-link check for the three changed documents, with all links resolved against the branch tree.
- A focused consistency check for canonical IDs, glossary terms, relation labels, and OD-02 limitation traceability.

If a command cannot run, report NOT RUN with the reason. No test is assumed to have passed merely because it is listed here.

## Evidence required

- Branch name, exact base SHA, exact final commit SHA and comparison against live `main`.
- Changed paths and before/after blob SHAs.
- NF-01..NF-04 and LOW finding disposition table: RESOLVED / PARTIAL / OPEN with exact file/section evidence.
- Checker source, normal run output, negative-test output, Python version and exit codes.
- Link-check and `git diff --check` results, or explicit NOT RUN.
- Confirmation that PR #2, PR #4, PR #29, `main`, OD decisions and memory ledgers were not modified.
- Limitations and remaining findings; AF-02 remains OPEN.

## Risks and stop conditions

- Stop if a finding requires editing a path outside the allowlist or changing an approved owner decision.
- Stop if a mapping cannot be supported by the exact A1/A3 source text; preserve ambiguity rather than asserting equivalence.
- Stop if PR ownership or branch/base assumptions materially change.
- Stop if the required regression guard cannot reliably detect the targeted contradiction; report the limitation rather than adding unapproved dependencies.
- This task produces a reviewable integration branch only. The owner alone decides whether and when any PR is opened or merged.
