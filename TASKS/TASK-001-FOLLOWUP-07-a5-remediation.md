# TASK-001-FOLLOWUP-07 — A5 remediation

## Status
IN PROGRESS — isolated follow-up branch; no PR opened and no merge authorized.

## Objective
Remediate A5 findings F-01 through F-05 from the independent review of FOLLOWUP-06, while preserving the already-validated NF-01, NF-03 and NF-04 documentary corrections. Produce a robust, reproducible V0 regression guard and accurate historical evidence.

## Context and dependencies
- Depends on the exact reviewed integration head `bab2433080f76aa70b1e097fab310220a68f15dd` from FOLLOWUP-06.
- The independent A5 report returned CHANGES REQUESTED: the checker fails on the real multi-gate row, has material false negatives, NF-02 retains a malformed SHA and mis-scoped comparison count, and the A1 map contains literal escaped newline text.
- Preserve all existing mapping decisions unless a concrete inconsistency is demonstrated.
- `AF-02` remains OPEN/BLOCKER. No A3 annotation or gate-closure decision is authorized.

## Allowed paths (exclusive)
1. `TASKS/TASK-001-FOLLOWUP-07-a5-remediation.md` (this contract and append-only progress record)
2. `scripts/validate_a1_a3_traceability.py`
3. `docs/MVP_FOUNDATION_SPEC.md`
4. `reports/discovery/A1-requirements-map.md`
5. `docs/REQUIREMENTS_TRACEABILITY.md`

## Forbidden paths
- `main`, all other branches' commits and PR refs, and all paths not listed above.
- `docs/OWNER-DECISIONS.md`, `AGENTS.md`, all PR #29-owned memory/continuity paths, all PR #24-owned issue/integration logs, and A3 source files.
- Do not change canonical gate definitions, owner decisions, A3 source, application code, dependencies, CI/workflows, repository settings, secrets, or external accounts.
- Do not create/update/close/merge a PR; do not merge or rebase; do not force-push or rewrite history.

## Expected outputs
- Checker that passes against the exact clean repository tree and fails closed on contradictory or malformed forward/reverse mappings, including the adversarial classes in the A5 report.
- Corrected NF-02 historical wording: only valid full SHA identifiers; comparison counts attached to the exact base/head pair and date/method, with separate numbers for the reconciliation commit and this follow-up head where appropriate.
- Corrected literal escaped-newline rendering defect.
- Accurate progress record: distinguish actual repository execution from synthetic/source-only tests; remove unsupported positive/negative PASS claims and unsupported runtime-version claims.
- A concise verification matrix and handoff instructions for independent A5.

## Acceptance criteria
1. `python3 -m py_compile scripts/validate_a1_a3_traceability.py` exits 0 in a real checkout of the exact final head.
2. `python3 scripts/validate_a1_a3_traceability.py` exits 0 against the unmodified exact final repository tree.
3. Negative tests use copies of the actual three source documents and prove non-zero exit for at least: contradictory 1:1/EQUIVALENT in counterpart or note; escaped and Unicode separators; compound/unknown disposition; duplicate forward/reverse rows; missing/extra canonical gates; omitted split gate; forward/reverse mismatch; cross-document disposition mismatch; missing REQ-10/T-10.
4. Positive and negative commands, Python version, exact HEAD, and exit codes are captured from the same checkout. If execution is not available, mark NOT RUN and do not claim acceptance.
5. Checker parsing must handle Markdown table pipes and code spans safely or explicitly reject ambiguous/malformed table rows; it must not silently skip contradictory content.
6. The checker validates all dispositions, canonical gate set U-01..U-15, forward/reverse primary mapping set agreement, duplicate keys, and relevant cross-document label agreement. It must not infer that every cross-reference is a primary mapping.
7. NF-02 has no malformed SHA string; comparison claims name the exact base and head and use independently reproducible counts. Do not call a 38-character abbreviation a full object ID.
8. Literal backslash-n sequences introduced in the A1 paragraph are removed and paragraphs render separately.
9. Preserve NF-01/NF-03/NF-04 corrections and keep AF-02 OPEN/BLOCKER.
10. No unapproved paths or owner decisions are changed.

## Required test commands and evidence
- `python3 --version`
- `python3 -m py_compile scripts/validate_a1_a3_traceability.py`
- `python3 scripts/validate_a1_a3_traceability.py`
- A temporary-copy adversarial fixture suite with exact mutation descriptions and exit codes; fixtures must be discarded and must not modify tracked files.
- `git diff --check`
- Markdown relative-link check for the three documents and repository-wide if feasible.
- GitHub branch/commit/compare/path-scope verification.
- Report V1–V4, build, product, CI, runtime/device, security and performance checks as NOT RUN unless actually executed and relevant.

## Risks
- Parser overreach could reject valid Markdown or silently normalize contradictory text. Prefer explicit fail-closed behavior.
- Existing PR #2 owns the same A1 documents; the overlap is inherited and must be disclosed for owner sequencing. Do not modify PR #2.
- The integration branch is based on unmerged work; do not describe its contents as accepted/main state.
- No independent review may be self-certified by the implementation coordinator.

## Stop conditions
Stop and report if exact base/branch state differs, another agent changes an allowed path, a fix requires an unlisted path, semantics require a new owner decision, or reliable execution evidence cannot be obtained. Do not weaken acceptance criteria to obtain a PASS.

## Progress record
- 2027-01-02: Created this isolated task branch from FOLLOWUP-06 head `bab2433080f76aa70b1e097fab310220a68f15dd`. No implementation changes yet. Independent A5 findings are accepted as remediation targets pending direct verification and tests.


## Progress record — remediation implementation (2027-01-02)

- Created isolated branch `agent/chatgpt/task-001-followup-07-a5-remediation-20270102` from FOLLOWUP-06 head `bab2433080f76aa70b1e097fab310220a68f15dd`; the branch's first commit adds this contract.
- Implemented source changes on this branch: hardened the Python traceability checker; corrected the exact historical SHA/comparison wording in the spec; removed literal escaped newline characters in the A1 map; made the A3-U-07/A3-U-08 traceability disposition labels explicit so the three crosswalks can be compared consistently.
- The checker is designed to validate exactly ten A3 forward rows, exactly fifteen canonical reverse gates, duplicate-key rejection, primary mapping-set equality across spec/A1 map/traceability, reverse/forward equality for every gate, disposition agreement across all three documents, Unicode NFKC normalization, escaped/code-span pipes, and the REQ-10/T-10 and glossary/evidence invariants. These are implementation intentions pending execution; they are **not yet verified**.
- **NOT RUN by coordinator:** Python syntax compilation, checker on a real checkout, positive/negative adversarial fixture suite, `git diff --check`, Markdown link/table checks. GitHub content readback is not a substitute for executing Python. Do not treat the implementation as accepted until Arena or another independent environment runs the exact commands against this branch's exact final HEAD and supplies logs/exit codes.
- NF-01, NF-03, NF-04 were preserved. NF-02 wording is corrected for the exact commit pairs; historical counts are not generalized between heads. AF-02 remains OPEN/BLOCKER. No PR opened, no merge, no main/PR #2/#4/#29/owner-decision/A3 source/memory ledger writes.
