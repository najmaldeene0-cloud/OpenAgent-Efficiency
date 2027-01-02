# TASK-001-FOLLOWUP-08 — checker repair after A5 re-review

## Status
IN PROGRESS — owner-authorized isolated remediation branch; no PR opened and no merge authorized.

## Objective
Repair the two clean-tree failures reported by A5 at FOLLOWUP-07 HEAD `a71b6ccdb4801336fb011c9e5cdad0ea8e52c451`, close the encoding/paraphrase bypasses X1–X4 where they are mechanically detectable, and preserve a reproducible regression suite. This is a bounded V0 documentation-guard task, not product verification.

## Authority and dependency
- Owner instruction in the current project conversation authorizes the coordinator to repair the reported defects directly rather than delegating implementation to Arena.
- Integration base is the exact unmerged FOLLOWUP-07 head `a71b6ccdb4801336fb011c9e5cdad0ea8e52c451`. This is an owner-authorized integration dependency, not accepted main state.
- FOLLOWUP-07 remains reviewed as CHANGES REQUESTED and is not modified in place.
- PR #2's A1 documents and PR #29's memory/continuity records remain untouched. No PR, merge, or main update is authorized.
- `AF-02` remains OPEN/BLOCKER.

## Allowed paths (exclusive to this task branch)
1. `TASKS/TASK-001-FOLLOWUP-08-checker-repair.md`
2. `scripts/validate_a1_a3_traceability.py`
3. `tests/test_validate_a1_a3_traceability.py`

No other paths are authorized. In particular, do not modify the A1 crosswalk documents, FOLLOWUP-07 contract, prompt archive, owner decisions, AGENTS.md, memory ledgers, A3 source, CI/workflows, product code, dependencies, or PR #2/#4/#29-owned content.

## Required fixes
1. Remove the assumption that a semicolon terminates the primary gate list. Parse every gate ID in a mapping cell, excluding only explicitly annotated non-primary cross-reference segments.
2. Recognize the documented U-13 phrase set semantically, including both "cross-reference only" and editorial wording equivalent to "this cross-reference is not ... the primary mapping". Do not depend on one literal sentence.
3. Normalize HTML entities and Unicode format controls before checking contradictory mapping claims.
4. Reject explicit one-to-one paraphrases and the EQUIV abbreviation as well as 1:1/EQUIVALENT forms.
5. Keep the X5 limitation explicit: a consistent coordinated relabel (e.g. SUBSET→RELATED in all crosswalks) cannot be proven semantically by a lexical checker. It remains a human-review obligation, not a claimed automated pass.

## Acceptance criteria
- The checker passes on the exact unmodified repository tree at the final task HEAD.
- Unit/regression tests cover the shipped U-02 multi-gate semicolon wording, U-13 cross-reference phrase variants, X1–X4, X5 limitation documentation, escaped/code-span pipes, and ordinary semicolon punctuation.
- Negative cases fail with a specific diagnostic; benign cases remain accepted.
- Syntax compilation, unit tests, clean-tree checker, and `git diff --check` are executed and reported with exact runtime, HEAD, and exit codes. If any cannot be executed, mark NOT RUN; do not imply acceptance.
- The independent A5 reviewer receives the exact final SHA and must repeat the clean-tree positive run and regression matrix.
- No mapping semantics, canonical gate definitions, owner decisions, or A3 source are changed.

## Governance and stop conditions
- Do not modify FOLLOWUP-07 after its independent review.
- Do not write to PR #2/#4/#29 branches or main.
- Do not open/update/close/merge a PR, rebase, force-push, rewrite history, or alter repository settings.
- Stop if the live base/head differs from the stated SHAs, another agent changes an allowed path, or any additional path is needed.
- Preserve the progress record honestly; GitHub content readback is not Python execution.
- Project continuity/arena ledgers are not edited in this task because their current ownership is separate; do not claim those records were updated.

## Progress record
- 2027-01-02: Created this follow-up after A5 returned CHANGES REQUESTED on FOLLOWUP-07. Owner requested that the coordinator perform the repair directly. No product code or product tests are in scope.
