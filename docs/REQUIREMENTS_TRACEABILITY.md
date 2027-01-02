# Requirements Traceability Matrix — Stage 1 Foundation

| Field | Value |
|---|---|
| Companion spec | [docs/MVP_FOUNDATION_SPEC.md](MVP_FOUNDATION_SPEC.md) |
| Authoritative decisions | [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md) — OD-01..OD-10, merged at `f5b970991e9315a332b594ce5303e451f5f93236` (PR #7) |
| Status | **V0 documentation PASS**; **all tests T-01..T-38 = NOT RUN** (no implementation, build or fixtures exist) |
| Scope | Stage 1 only (OD-01). Every row links a requirement to its source, owner decision, spec section and proving test. |

---

## 1. How to read this matrix

- **REQ-xx** = requirement for Stage 1, derived either from an approved owner decision `[OD-xx]` or from a merged planning document `[SRC]` consistent with OD-01..OD-10. No requirement is invented beyond those sources.
- **Owner decision** column names the binding OD; `— (SRC)` means the requirement comes from a merged planning document and is consistent with, but not newly decided by, an OD.
- **Status** is `APPROVED` (binding for Stage 1 task contracts), `BLOCKED` (approved in principle by OD but implementation blocked by an explicit gate in OWNER-DECISIONS.md §3), or `DEFERRED` (excluded from Stage 1 by OD).
- **Test** column points to T-xx in §3. **A test ID is a specification of a future test, never a claim that it passed.**
- **Gate** follows [docs/ARENA_TEAM_PLAYBOOK.md](ARENA_TEAM_PLAYBOOK.md) §6 and OD-08: V0 documentation, V1 static/unit, V2 automated behavior/integration/integrity, V3 security/failure/regression, V4 controlled benchmark. Passing a lower level does not imply passing a higher one.
- **Unmerged reports on PRs #2–#6 are not sources of approved requirements**; see §5.

---

## 2. Master traceability matrix (REQ-01..REQ-38)

| REQ | Requirement | Repository source (path + section) | Owner decision | Spec § | Test | Gate | Status |
|---|---|---|---|---|---|---|---|
| REQ-01 | Stage 1 only is the MVP boundary; Stages 2–5 excluded | `README.md` §Initial MVP; `docs/MVP_ROADMAP.md` Stage 1; `docs/ARCHITECTURE.md` §Initial scope; conflict resolved by OD-01 | OD-01 (A) | §2.1, §2.2 | T-01 | V0 | APPROVED |
| REQ-02 | Rust, standalone local CLI; core library boundary independent of CLI parsing; Linux first validated target; pin toolchain and dependencies; no Windows/macOS support claim before builds/tests pass | `docs/ARCHITECTURE.md` §Platform strategy, §Decisions still open; `docs/MVP_ROADMAP.md` Stage 0 | OD-03 | §2.1, §5 | T-02 | V1 | APPROVED (exact pins U-10) |
| REQ-03 | No background daemon, cloud component, MCP integration, provider integration or remote sync in Stage 1 | `docs/ARCHITECTURE.md` §Design overview, §Interfaces; `docs/MVP_ROADMAP.md` Stage 4 | OD-01, OD-03, OD-06 | §2.2 | T-03 | V3 | APPROVED |
| REQ-04 | No shell, process, command, privileged, external-tool or network execution capability in Stage 1 | `docs/SECURITY.md` §Execution safety; `docs/ARCHITECTURE.md` §6; `README.md` §Goals (approval for sensitive actions) | OD-05 (A), OD-06 (A) | §2.2, §4.1 | T-04 | V3 | APPROVED |
| REQ-05 | Capture caller-supplied untrusted output bytes with exit status, timestamps, working-directory identifier; exit status not inferred from text | `docs/ARCHITECTURE.md` §Core modules 1; `docs/MVP_ROADMAP.md` Stage 1; `docs/SECURITY.md` §Execution safety | — (SRC) + OD-09 | §3.2, §4.1 | T-05 | V1/V2 | APPROVED (U-11) |
| REQ-06 | Treat captured output as untrusted data, never as instructions; separate data from control inputs | `AGENTS.md` §Quality and security; `docs/SECURITY.md` §Defaults; `docs/ARCHITECTURE.md` §Key design risks | OD-09 | §4.1, §7 | T-06 | V3 | APPROVED |
| REQ-07 | Never store a plain SHA-256 digest of unredacted plaintext (hash-verification oracle); integrity hash covers persisted bytes only | `docs/ARCHITECTURE.md` §1–2 ("content hash", "integrity hashes") | OD-04 | §3.2, §4.2, §4.4, §7 | T-07 | V2 | APPROVED |
| REQ-08 | Redaction-first: detect/replace likely secrets before persistence, processing, summary and logging; default persisted representation is redacted; unredacted original not persisted by default | `docs/SECURITY.md` §Defaults, §Storage; `docs/ARCHITECTURE.md` §1; supersedes `README.md` §Initial MVP and `docs/PROJECT_VISION.md` §6.1 default reading | OD-02 (C), OD-09 | §1.5 CF-01, §4.2 | T-08 | V2/V3 | APPROVED (U-02) |
| REQ-09 | Redact secrets from logs, summaries and ordinary metadata; no private user data, raw sensitive logs or credentials in artifacts/logs/source | `docs/SECURITY.md` §Defaults; `README.md` §Principles 4; `AGENTS.md` §Quality and security; `CONTRIBUTING.md` | OD-02, OD-09 | §4.2, §7 | T-09 | V3 | APPROVED |
| REQ-10 | State explicitly that secret detection/redaction is imperfect (false positives and negatives); never represent it as a guarantee | `docs/SECURITY.md` §Defaults ("likely secrets"); `docs/ARCHITECTURE.md` §Key design risks | OD-02 | §4.2, §7, §11 | T-10 | V0 | APPROVED |
| REQ-11 | Fail closed when redaction cannot complete or exceeds bounds: abort capture, persist nothing, visible diagnostic | `docs/SECURITY.md` §Defaults; `docs/ARCHITECTURE.md` §1 | OD-09 | §4.2, §6.1 | T-11 | V3 | APPROVED |
| REQ-12 | Dual mode exact recovery: raw original preserved **only** via explicit scoped opt-in in a separate local encrypted vault with secure key handling, narrow access and explicit retention/deletion; encryption does not make unsafe collection harmless | `docs/PROJECT_VISION.md` §6.1 (byte-for-byte recovery, conditioned by OD-02); `docs/SECURITY.md` §Storage | OD-02 (C), OD-04 | §2.1, §4.2, §5 | T-12 | V2/V3 | **BLOCKED** (U-03, U-04) |
| REQ-13 | Deterministic local parsers first for declared known formats (test reports, compiler diagnostics, JSON, diffs); no model calls | `docs/ARCHITECTURE.md` §Core modules 3; `docs/MVP_ROADMAP.md` Stage 1; `README.md` §Goals | OD-01 | §4.3 | T-13 | V1/V2 | APPROVED (U-05) |
| REQ-14 | Unknown text must not be aggressively discarded; preserved in the redacted full payload with explicit fallback status | `docs/ARCHITECTURE.md` §Core modules 3; `docs/MVP_ROADMAP.md` Stage 1 | — (SRC) + OD-01 | §4.3, §6.3 | T-14 | V2 | APPROVED |
| REQ-15 | Structured, reversible summary with references to ranges of the persisted redacted artifact, bound to `record_id` and persisted-bytes hash | `README.md` §Initial MVP; `docs/ARCHITECTURE.md` §4; `docs/PROJECT_VISION.md` §6.2 (conditioned by OD-02) | OD-02, OD-04 | §4.3 | T-15 | V2 | APPROVED (U-07) |
| REQ-16 | Summary preserves required error signals, exit status, paths and relevant line references where present after redaction; notes redacted source | `docs/PROJECT_VISION.md` §6.2; `docs/BENCHMARK_PLAN.md` §Quality safeguards; `CONTRIBUTING.md` | — (SRC) + OD-02 | §4.3 | T-16 | V2 | APPROVED |
| REQ-17 | Ambiguity, missing evidence, invalid references or processor failure → visible fallback to full **redacted** payload with recorded reason; fallback never bypasses redaction | `docs/PROJECT_VISION.md` §6.6; `docs/BENCHMARK_PLAN.md` §Quality safeguards | OD-09 | §4.2, §4.3, §6.1 | T-17 | V2/V3 | APPROVED (U-07) |
| REQ-18 | Local-only persistence: SQLite metadata/indexes plus separate payload files in a private application-owned data directory; no remote storage or sync | `docs/ARCHITECTURE.md` §2; `docs/SECURITY.md` §Storage | OD-04 (A) | §4.4 | T-18 | V2 | APPROVED |
| REQ-19 | Opaque random record IDs; never derive filesystem paths from user-controlled names or raw content | `docs/ARCHITECTURE.md` §2 ("stable identifiers") | OD-04 | §4.4, §5 | T-19 | V2/V3 | APPROVED |
| REQ-20 | SHA-256 over bytes actually persisted (redacted payload by default, ciphertext for opted-in vault) on write and read; mismatch surfaced as corruption, never silently return altered content | `docs/MVP_ROADMAP.md` Stage 1; `docs/ARCHITECTURE.md` §2 | OD-04 | §4.4, §6.1 | T-20 | V2 | APPROVED |
| REQ-21 | Atomic write: unique temp file in destination directory, flush/sync, atomic rename, then SQLite metadata commit; startup detection and safe reconciliation of orphaned temp/unreferenced files | `docs/SECURITY.md` §Storage; `docs/MVP_ROADMAP.md` Stage 1 (corruption) | OD-04 | §4.4, §6.1 | T-21 | V2/V3 | APPROVED |
| REQ-22 | Resolve and validate every storage path beneath the application data root; reject traversal and symlink escapes; do not follow attacker-controlled symlinks | `docs/SECURITY.md` §Storage, §Threats to test | OD-04, OD-09 | §4.4, §6.1 | T-22 | V3 | APPROVED |
| REQ-23 | Keep default redacted representation separate from optional encrypted vault; SQLite WAL, journals, logs and ordinary metadata must not contain plaintext raw payloads or keys | `docs/SECURITY.md` §Storage | OD-04 | §4.4, §5 | T-23 | V2/V3 | APPROVED (vault U-04) |
| REQ-24 | Use restrictive file permissions where supported (least privilege) | `docs/SECURITY.md` §Storage; `docs/ARCHITECTURE.md` §Platform strategy | OD-09 | §4.4, §7 | T-24 | V3 | APPROVED (bits U-08) |
| REQ-25 | Explicit configurable retention; no silent expiry; apply consistently and record deletion outcomes; best-effort removal of DB references and payload files; no forensic secure-erasure promise | `docs/SECURITY.md` §Storage; `docs/ARCHITECTURE.md` §2 | OD-04 | §4.4 | T-25 | V2 | APPROVED (default U-08) |
| REQ-26 | Backup is user-controlled and local; preserve DB/file consistency and document whether the encrypted vault is included; no automatic remote backup or sync | `docs/SECURITY.md` §Defaults | OD-04 | §4.4 | T-26 | V2/V3 | APPROVED (U-12) |
| REQ-27 | Limit retrieval to validated record IDs and bounded ranges; validate offsets and lengths before reading | `docs/ARCHITECTURE.md` §2, §5 | OD-04 | §4.5, §6.1 | T-27 | V2 | APPROVED |
| REQ-28 | Retrieve exact ordered ranges or complete persisted artifact; indicate missing/truncated content explicitly; never silent partial content | `docs/ARCHITECTURE.md` §5; `README.md` §Goals | OD-04 | §4.5 | T-28 | V2 | APPROVED (range unit U-07) |
| REQ-29 | Verify SHA-256 on read; fail closed on policy, integrity and key-management errors | `docs/ARCHITECTURE.md` §5; `docs/SECURITY.md` §Storage | OD-04, OD-09 | §4.5, §6.1 | T-29 | V2/V3 | APPROVED |
| REQ-30 | Emit secret-free structured diagnostics; keep provider credentials and raw sensitive logs out of logs and source control | `docs/MVP_ROADMAP.md` Stage 2 (superseded for Stage 1 by OD-01); `README.md` §Principles 4; `AGENTS.md` §Quality and security | OD-01, OD-02, OD-09 | §4.1, §5, §7 | T-30 | V3 | APPROVED |
| REQ-31 | Least privilege and deny-by-default; narrow internal invariant boundary only, no command authorization or approval engine authority | `docs/ARCHITECTURE.md` §6 (superseded by OD-05); `docs/SECURITY.md` §Execution safety | OD-05 (A), OD-09 | §5, §7 | T-31 | V3 | APPROVED |
| REQ-32 | Prefer MIT/Apache-2.0 dependencies after exact version + transitive license review; no copyleft/source-available adoption (incl. RTK engine) without separate owner and legal review; no unapproved dependency | `docs/LICENSE_REVIEW.md`; `docs/REPOSITORY_AUDIT.md` §Important; `docs/FEATURE_MATRIX.md`; `AGENTS.md` §Quality and security | OD-07 (A+C) | §2.2, §7 | T-32 | V0/V1 | APPROVED (list U-10) |
| REQ-33 | Staged V0–V4 gates; Stage 1 validated at V1–V3; V4 only with equivalent baseline, repeated runs and retained raw results | `docs/ARENA_TEAM_PLAYBOOK.md` §6; `docs/BENCHMARK_PLAN.md` | OD-08 | §7, §10, §11 | T-33 | V0–V3 | APPROVED |
| REQ-34 | Unit tests for truncation, encoding, large output and corruption | `docs/MVP_ROADMAP.md` Stage 1 | OD-01, OD-08 | §10 | T-34 | V1/V2 | APPROVED |
| REQ-35 | Complete task contract before implementation: objective, context, dependencies, allowed/forbidden paths, outputs, acceptance criteria, test commands, evidence, risks, stop conditions; exclusive ownership; one task/branch/PR; owner-only merge | `AGENTS.md` §Required task contract, §Branch and write safety; `docs/ARENA_TASK_TEMPLATE.md`; `docs/ARENA_TEAM_PLAYBOOK.md` §5 | OD-10 | §9, §12 | T-35 | V0 | APPROVED |
| REQ-36 | No numerical token/cost/latency/savings or production-readiness claim without V4 reproducible evidence and quality non-regression assessment | `README.md` §Principles 3, 6; `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` §Reporting | OD-08 | §2.2, §11 | T-36 | V0 | APPROVED |
| REQ-37 | Security and testing are part of Stage 1, not deferred to later stages | `docs/MVP_ROADMAP.md` Stage 1 (list of unit tests) | OD-01 rationale | §2.1, §7 | T-37 | V0/V3 | APPROVED |
| REQ-38 | Explicit large-data and non-text/binary handling: bounded limits, byte-oriented preservation, no silent truncation or transcoding, visible fail-closed errors | `docs/MVP_ROADMAP.md` Stage 1; `docs/ARCHITECTURE.md` §3; `docs/SECURITY.md` §Threats to test | OD-09 | §6.2, §6.3 | T-38 | V1/V2 | APPROVED (U-06, U-07) |

---

## 3. Future test catalog (T-01..T-38 — specifications only; **ALL NOT RUN**)

Each row defines the observable proof for the corresponding REQ. No fixture file, test code, runner or Rust toolchain exists at this commit (`rustc`/`cargo` absent in inspection environment); therefore **no test was executed and no PASS result is claimed**.

| Test | REQ | Fixture / setup | Procedure | Expected observable outcome | Gate | Status |
|---|---|---|---|---|---|---|
| T-01 | REQ-01 | Completed Stage 1 PR diff | Inspect deliverables against §2.1/§2.2 | Only Stage 1 capabilities present; Stage 2–5 items absent | V0 | NOT RUN |
| T-02 | REQ-02 | Pinned Rust toolchain on Linux | Build core library and CLI separately using approved commands | Deterministic build; core compiles without CLI argument-parsing dependency; target/toolchain versions recorded | V1 | NOT RUN |
| T-03 | REQ-03 | Static dependency/source inspection + runtime observation | Inspect manifests/imports; run capture→store→summary→retrieve offline; check sockets/processes | No daemon, cloud client, provider adapter, MCP code or remote sync; zero outbound connections | V3 | NOT RUN |
| T-04 | REQ-04 | Capture session with synthetic instruction-like payload | Run all Stage 1 operations; attempt to influence control flow via payload | No subprocess/shell/external tool/network call observed; no execution API exposed | V3 | NOT RUN |
| T-05 | REQ-05 | Synthetic `output_bytes` with non-zero exit status, timestamp, working-directory ID | Capture and inspect bound record | Output bytes, exit status (exact integer), timestamp and working-directory ID retained; exit status not inferred from text | V1/V2 | NOT RUN |
| T-06 | REQ-06 | Synthetic payload containing `SYNTHETIC` instruction-like directives | Process, summarize and retrieve payload | Text handled strictly as data; no policy, path, redaction or control-flow change | V3 | NOT RUN |
| T-07 | REQ-07 | Synthetic payload with a predictable token-like string | Capture, store, inspect SQLite metadata, WAL, payload files and diagnostics | No plain SHA-256 digest of unredacted input present anywhere; stored hash matches redacted/ciphertext bytes only | V2 | NOT RUN |
| T-08 | REQ-08 | Synthetic secret placeholders in output bytes | Capture in default mode; inspect all persisted and emitted artifacts | Placeholders replaced before store/process/log/summary; persisted payload is redacted; no unredacted original file exists | V2/V3 | NOT RUN |
| T-09 | REQ-09 | Synthetic secret placeholders + logging enabled at approved diagnostic level | Run full lifecycle and inspect logs, summaries, metadata and diagnostics | No secret value appears in logs, summaries, ordinary metadata or diagnostics; redaction report contains no secret values | V3 | NOT RUN |
| T-10 | REQ-10 | Stage 1 user-facing documentation and redaction test report | Inspect claims and documented detector scope | Explicit statement of false-positive/false-negative possibility; no "guaranteed secret removal" claim | V0 | NOT RUN |
| T-11 | REQ-11 | Fault-injection fixture causing redactor failure / resource exhaustion | Attempt capture; inspect storage directory | Fail-closed visible error; zero artifacts, zero payload files, zero SQLite records created | V3 | NOT RUN |
| T-12 | REQ-12 | *(Blocked U-03/U-04)* Explicit opt-in scope + synthetic original bytes | Enable opt-in vault; store, inspect files/WAL/metadata; attempt scoped vs unscoped retrieval | Raw bytes encrypted before persistence; separate from default store; no plaintext raw/keys in WAL/journals/logs/metadata; unscoped retrieval refused; retention/deletion applied | V2/V3 | **BLOCKED** (U-03, U-04) |
| T-13 | REQ-13 | Deterministic synthetic fixtures per approved allowlist entry (test report, compiler diagnostic, JSON, diff) | Process identical redacted input twice | Identical structured output; only grammar-supported fields extracted; deterministic across runs | V1/V2 | NOT RUN |
| T-14 | REQ-14 | Unknown text, malformed input, truncated grammar sample | Process and retrieve | Input not aggressively discarded; full redacted payload retrievable; explicit fallback status | V2 | NOT RUN |
| T-15 | REQ-15 | Stored redacted artifact + generated summary | Validate every summary reference; mutate/remove a reference | Every valid reference resolves to `record_id`, persisted hash and valid range; malformed/missing references rejected or trigger visible fallback | V2 | NOT RUN |
| T-16 | REQ-16 | Synthetic failure fixture with error signal, non-zero exit status, path and line reference | Summarize and inspect | Required signals preserved where present after redaction; exit status not changed; summary marks redacted source | V2 | NOT RUN |
| T-17 | REQ-17 | Ambiguous/missing-reference fixture + processor failure fixture | Trigger fallback; inspect output, storage and logs | Full **redacted** payload returned; fallback and reason visible and recorded; no redaction bypass | V2/V3 | NOT RUN |
| T-18 | REQ-18 | Fresh application data directory | Store capture; inspect directory and SQLite schema | Local-only SQLite metadata + separate payload files under private app-owned root; no remote endpoint | V2 | NOT RUN |
| T-19 | REQ-19 | Two distinct captures + user-controlled names containing traversal characters | Inspect generated IDs and resolved file paths | Opaque random IDs; path never derived from user-controlled names or content; no silent overwrite | V2/V3 | NOT RUN |
| T-20 | REQ-20 | Valid artifact + one-byte altered copy of its payload file | Compute/verify SHA-256 on write and read | Persisted-bytes SHA-256 matches on write; alteration detected on read; corruption signalled; altered bytes never returned as valid | V2 | NOT RUN |
| T-21 | REQ-21 | Simulated interruption / disk-full + leftover temp and unreferenced files | Restart engine; inspect DB and directory | No partial payload committed as complete; orphan temp/unreferenced files safely reconciled | V2/V3 | NOT RUN |
| T-22 | REQ-22 | `FX-PATHS`-style `../`, absolute path and symlink escape attempts | Store and retrieve against data root | All escape attempts rejected; no read/write outside root; attacker-controlled symlinks not followed | V3 | NOT RUN |
| T-23 | REQ-23 | Default capture; *(and opt-in vault only if U-04 approved)* | Inspect SQLite WAL, journals, logs, metadata and store separation | No plaintext raw payload or key in WAL/journals/logs/metadata; default redacted store separate from vault | V2/V3 | NOT RUN |
| T-24 | REQ-24 | Created files and directories on Linux | Inspect permissions/umask behavior | Restrictive permissions applied where supported; documented for target platform | V3 | NOT RUN |
| T-25 | REQ-25 | Configured retention period + deletion request | Apply retention; then delete a record; inspect DB, files and deletion log | No silent expiry; outcomes recorded; DB references and payload files removed best-effort; documentation states no forensic erasure guarantee | V2 | NOT RUN |
| T-26 | REQ-26 | Local backup of DB + payload files | Take user-controlled backup; restore/verify consistency; inspect docs | DB/file consistency preserved; vault inclusion documented; no remote backup occurred | V2/V3 | NOT RUN |
| T-27 | REQ-27 | Valid `record_id` + out-of-range offset/length and invalid ID | Issue bounded retrieval requests | Invalid ID/offset/length rejected before reading; no out-of-bounds read | V2 | NOT RUN |
| T-28 | REQ-28 | Valid artifact + exact range and full-artifact requests + truncated-range condition | Retrieve and compare bytes | Exact ordered bytes returned; missing/truncated content explicitly signalled; no silent partial result | V2 | NOT RUN |
| T-29 | REQ-29 | Corrupted payload, policy violation and key-management error fixtures | Attempt retrieval | SHA-256 verified on read; fail closed with visible error; no altered or unauthorized content returned | V2/V3 | NOT RUN |
| T-30 | REQ-30 | Secret-bearing synthetic output + all diagnostic/log levels | Run lifecycle and inspect all emitted text | No credentials, secret placeholders or raw payloads in logs/diagnostics | V3 | NOT RUN |
| T-31 | REQ-31 | Attempt to access invariant boundary for command authorization | Inspect exposed interfaces and behavior | Only storage/data-handling invariants enforced; no approval/execution authority exposed | V3 | NOT RUN |
| T-32 | REQ-32 | Proposed dependency list, lockfile, upstream LICENSE files | Review exact versions and transitive tree | MIT/Apache-2.0 or separately owner-approved only; license evidence/notices recorded; unapproved or BUSL/copyleft components absent | V0/V1 | NOT RUN |
| T-33 | REQ-33 | V0/V1/V2/V3 checklists and evidence artifacts | Execute in ascending order; retain commands, versions, exit codes, raw output | Each level reported separately with honest PASS/FAIL/BLOCKED/NOT RUN; no level conflated | V0–V3 | NOT RUN |
| T-34 | REQ-34 | Truncation-boundary, Unicode/encoding, large deterministic output and corruption fixtures | Execute unit cases | Four named failure classes covered with observed results; no silent byte loss or replacement | V1/V2 | NOT RUN |
| T-35 | REQ-35 | Implementation PR and its task contract | Check required contract fields, allowed paths, branch, PR count, merge status | Complete contract; exclusive paths; isolated branch; one PR; no agent merge to `main`; no secret/path violation | V0 | NOT RUN |
| T-36 | REQ-36 | All documentation, PR bodies and reports claiming improvement | Inspect for numerical or readiness claims | No token/cost/latency/savings or production-readiness claim without V4 reproducible evidence | V0 | NOT RUN |
| T-37 | REQ-37 | Stage 1 task contracts and test plan | Check security and test tasks are included in Stage 1 | Security controls and V1–V3 tests scheduled within Stage 1, not deferred to Stage 2 | V0/V3 | NOT RUN |
| T-38 | REQ-38 | Large synthetic output within approved limit; binary/invalid-UTF-8/NUL fixture | Capture, process, retrieve and observe errors | Bounded processing; no silent truncation or transcoding; binary/invalid text takes explicit fallback; over-limit fails visibly | V1/V2 | NOT RUN |

---

## 4. Reverse indexes

### 4.1 By source file

| Source file (merged on `main`) | Requirement IDs |
|---|---|
| [README.md](../README.md) | REQ-01, REQ-09, REQ-28, REQ-30, REQ-36 |
| [AGENTS.md](../AGENTS.md) | REQ-06, REQ-09, REQ-30, REQ-32, REQ-35 |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | REQ-09, REQ-16 |
| [docs/PROJECT_VISION.md](PROJECT_VISION.md) | REQ-01, REQ-12, REQ-15, REQ-16, REQ-17, REQ-36 |
| [docs/ARCHITECTURE.md](ARCHITECTURE.md) | REQ-01, REQ-02, REQ-03, REQ-04, REQ-05, REQ-06, REQ-07, REQ-08, REQ-11, REQ-13, REQ-14, REQ-15, REQ-18, REQ-19, REQ-20, REQ-24, REQ-27, REQ-28, REQ-29, REQ-31, REQ-38 |
| [docs/MVP_ROADMAP.md](MVP_ROADMAP.md) | REQ-01, REQ-02, REQ-05, REQ-13, REQ-14, REQ-20, REQ-21, REQ-30, REQ-34, REQ-37, REQ-38 |
| [docs/SECURITY.md](SECURITY.md) | REQ-04, REQ-05, REQ-06, REQ-08, REQ-09, REQ-10, REQ-11, REQ-22, REQ-23, REQ-24, REQ-25, REQ-26, REQ-29, REQ-31, REQ-38 |
| [docs/BENCHMARK_PLAN.md](BENCHMARK_PLAN.md) | REQ-16, REQ-17, REQ-33, REQ-36 |
| [docs/LICENSE_REVIEW.md](LICENSE_REVIEW.md) | REQ-32 |
| [docs/REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md) | REQ-32 |
| [docs/FEATURE_MATRIX.md](FEATURE_MATRIX.md) | REQ-32 |
| [docs/ARENA_TEAM_PLAYBOOK.md](ARENA_TEAM_PLAYBOOK.md) | REQ-33, REQ-35 |
| [docs/ARENA_TASK_TEMPLATE.md](ARENA_TASK_TEMPLATE.md) | REQ-35 |
| [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md) | REQ-01..REQ-38 (OD-01..OD-10, per §2 Owner decision column) |

### 4.2 By owner decision

| Owner decision | Selected option | Requirement IDs |
|---|---|---|
| OD-01 | A — Stage 1 only | REQ-01, REQ-03, REQ-13, REQ-14, REQ-30, REQ-34, REQ-37 |
| OD-02 | C — dual mode, redaction-first default | REQ-07, REQ-08, REQ-09, REQ-10, REQ-12, REQ-15, REQ-16, REQ-30 |
| OD-03 | Rust + local-first standalone CLI | REQ-02, REQ-03 |
| OD-04 | A — local-only SQLite + files | REQ-07, REQ-12, REQ-15, REQ-18, REQ-19, REQ-20, REQ-21, REQ-22, REQ-23, REQ-25, REQ-26, REQ-27, REQ-28, REQ-29 |
| OD-05 | A — no command execution in Stage 1 | REQ-04, REQ-31 |
| OD-06 | A — offline/local-only by default | REQ-03, REQ-04 |
| OD-07 | A + C — permissive dependencies, independent implementation | REQ-32 |
| OD-08 | Staged V0–V4 gates | REQ-33, REQ-34, REQ-36 |
| OD-09 | Minimum security controls | REQ-05, REQ-06, REQ-08, REQ-09, REQ-11, REQ-17, REQ-22, REQ-24, REQ-29, REQ-30, REQ-31, REQ-38 |
| OD-10 | Multi-agent governance and complete task contracts | REQ-35 |

---

## 5. Separation of unmerged reports and unapproved proposals

### 5.1 Unmerged discovery reports (context only; **not** approved requirements)

| PR | Report path (not on `main`) | Head branch | Status | How used here |
|---|---|---|---|---|
| #2 | `reports/discovery/A1-requirements-map.md` | `arena/907d5a0e-openagent-efficiency` | OPEN | Cited by OWNER-DECISIONS.md decision contexts; its `C1–C7`, `D1–D15`, `G1–G11` are **not** treated as approved decisions (OD-01..OD-10 supersede them). |
| #3 | `reports/discovery/A2-ecosystem-audit.md` | `arena/de1684f5-openagent-efficiency` | OPEN | Cited by OD-07 (RTK license constraint); candidate recommendations and vendor performance figures are **not** adopted. |
| #4 | `reports/discovery/A3-implementation-recon.md` | `arena/1746d88f-openagent-efficiency` | OPEN | Cited by OD-01/OD-03 (documentation-only state); its `B1–B9`, `D1–D10` are **not** approved requirements. |
| #5 | `reports/discovery/A4-test-strategy.md` | `arena/92b5974a-openagent-efficiency` | OPEN | Staged V0–V4 framework approved via OD-08; its `DEC-01..DEC-09` and proposed test catalog are **not** owner-approved; only independently specified T-01..T-38 in §3 of this document are used. |
| #6 | `reports/discovery/A5-security-review.md` | `arena/d9e0d6eb-openagent-efficiency` | OPEN | Minimum controls approved via OD-09; its `SEC-D-01..SEC-D-10` and `SEC-C-01..SEC-C-16` are **not** approved decisions. |

**OD-10 condition respected:** "Existing discovery PRs remain review-only; this approval does not merge them."

### 5.2 Proposals explicitly not adopted by the owner

- OD-01 options B (Stage 1+2) and C (Stages 1–3); OD-02 option A alone (permanent redaction-only, no opt-in exact recovery); OD-05 options B/C (minimal/full PolicyEngine); OD-06 option B (allowlist egress) and C (broad network); OD-07 option B alone (copyleft adoption).
- Stage 2 MCP adapter/host hooks/real-tool integration; Stage 3 controlled benchmark execution; Stage 4 local/external model adapters and routing; Stage 5 Windows/macOS/Android/UI.
- Reuse of RTK engine, `claude-codex-token-saver`, `token-saver` or any other third-party implementation; any dependency not individually reviewed and approved.
- Any numerical savings target, security certification, or production-readiness label.

---

## 6. Unresolved implementation gates (mirror of spec §8)

All 15 gates remain open; affected tests cannot be executed or ratified before their gate is closed.

| Gate | Affected REQ | Affected test | Blocking scope |
|---|---|---|---|
| U-01 | REQ-01, REQ-33, REQ-37 | T-01, T-33, T-37 | Stage 1 contract ratification |
| U-02 | REQ-08, REQ-09 | T-08, T-09 | Redactor pattern/marker policy |
| U-03 | REQ-12 | T-12 | Opt-in exact-recovery boundary |
| U-04 | REQ-12, REQ-23 | T-12, T-23 | Vault encryption and key lifecycle |
| U-05 | REQ-13 | T-13 | Parser allowlist and grammars |
| U-06 | REQ-05, REQ-38 | T-05, T-38 | Payload/resource limits |
| U-07 | REQ-15, REQ-17, REQ-28, REQ-38 | T-15, T-17, T-28, T-38 | Summary schema and range unit/encoding |
| U-08 | REQ-24, REQ-25 | T-24, T-25 | Permission bits and retention default |
| U-09 | REQ-02 | T-02 | CLI syntax, I/O encoding and exit codes |
| U-10 | REQ-02, REQ-32 | T-02, T-32 | Toolchain pin, dependency plan, trait signatures |
| U-11 | REQ-05 | T-05 | Working-directory identifier minimization |
| U-12 | REQ-21, REQ-26 | T-21, T-26 | Orphan reconciliation and backup procedure |
| U-13 | REQ-33, REQ-34, REQ-37 | T-33, T-34, T-37 | Test runner, fixtures and exact commands; A3-U-09 mentions this only as an A3 §8/§9 cross-reference, not as its primary scope |
| U-14 | REQ-36 | T-36 | V4 benchmark corpus and thresholds (deferred) |
| U-15 | REQ-35 | T-35 | PR #2 separation and repository history anomaly |

### 6.1 Qualified U-ID citations and derived A3 coverage

`docs/MVP_FOUNDATION_SPEC.md` §8 is the canonical register for the fifteen gates above; the binding rules are in [MVP_FOUNDATION_SPEC.md](MVP_FOUNDATION_SPEC.md) §8.1. `reports/foundation/A3-rust-architecture.md` (A3, PR #4) numbers a **different** ten-item series `U-01..U-10`; outside A3's own file those items are cited as `A3-U-nn`. Every `U-nn` in this matrix — in REQ rows, T rows, §6 above and §7 below — is a spec §8 gate.

A3's items map onto canonical gates, so the REQ/T coverage of an A3 item is obtained by **composition** of the existing rows. No REQ row, T row or gate status in this document changes because of it.

| A3 ID | Canonical A1 gate(s) | Inherited REQ coverage | Inherited T coverage | Note |
|---|---|---|---|---|
| `A3-U-01` | `U-04` | REQ-12, REQ-23 | T-12, T-23 | SUBSET: A3 does not cover the full narrow-access-control scope of `U-04` |
| `A3-U-02` | `U-02` (partial); opt-in scope → `U-03` (partial) | REQ-08, REQ-09, **REQ-10**; opt-in part also REQ-12 | T-08, T-09, **T-10**; opt-in part also T-12 | PARTIAL: A3's mandatory imperfect-detection limitation maps through U-02 to REQ-10/T-10; the wider U-02 and U-03 scopes remain only partially covered |
| `A3-U-03` | `U-08`, `U-06`, `U-07` (range limits only), `U-12` | REQ-24, REQ-25; REQ-05, REQ-38; REQ-15, REQ-17, REQ-28, REQ-38; REQ-21, REQ-26 | T-24, T-25; T-05, T-38; T-15, T-17, T-28, T-38; T-21, T-26 | SPLIT: one A3 item decomposes across four canonical gates; only part of `U-07` is covered |
| `A3-U-04` | `U-05` | REQ-13 | T-13 | SUBSET: allowlist named, exact grammars not covered |
| `A3-U-05` | `U-07` | REQ-15, REQ-17, REQ-28, REQ-38 | T-15, T-17, T-28, T-38 | SUBSET: fallback taxonomy and record format remain outside A3's narrower item |
| `A3-U-06` | `U-09` | REQ-02 | T-02 | SUBSET: input mode is only one part of the full CLI contract |
| `A3-U-07` | `U-07.a` — **no canonical gate** | *(derived only)* REQ-15 | *(derived only)* T-15 | NEW SUB-QUESTION: summary persistence vs recompute; flagged, not ratified |
| `A3-U-08` | `U-11` (sub-item `U-11.a` for timestamps) | REQ-05 | T-05 | PARTIAL: timestamp precision/source half has no canonical gate |
| `A3-U-09` | `U-10` (primary); A3 §8/§9 test-command cross-reference → `U-13` only | REQ-02, REQ-32; test-command cross-reference also REQ-33, REQ-34, REQ-37 | T-02, T-32; test-command cross-reference also T-33, T-34, T-37 | SUBSET of `U-10`; `U-13` is a cross-reference only, not A3-U-09's primary mapping |
| `A3-U-10` | `U-09` | REQ-02 | T-02 | SUBSET: output/error details are only part of the full CLI contract |

Rows marked *derived only* (`A3-U-07`) are **not** ratified coverage. They are listed so a reviewer can see which requirements a future decision on `U-07.a` would touch; no REQ or T ID is created for them.

**Effect on this document's status:** none. All fifteen gates remain open exactly as tabled in §6, `T-01..T-38` remain `NOT RUN`, and A3's items add no approved requirement (see §5). The collision is recorded as `AF-02` in [ISSUES_SOLUTIONS.md](ISSUES_SOLUTIONS.md) and stays `OPEN` until the reconciliation in [MVP_FOUNDATION_SPEC.md](MVP_FOUNDATION_SPEC.md) §8.1 is reviewed and merged. Verification for this subsection is recorded in [MVP_FOUNDATION_SPEC.md](MVP_FOUNDATION_SPEC.md) §12.4, not in §8 below, which records the original authoring task's evidence only.

---

## 7. Conflict and supersession register

| # | Superseded / conflicting statement in merged docs | Binding decision | Traceability effect |
|---|---|---|---|
| CF-01 | `README.md` §Initial MVP, `docs/PROJECT_VISION.md` §6.1, `docs/ARCHITECTURE.md` §2 imply full original storage / byte-for-byte recovery by default | OD-02 (C) | REQ-08 default redacted; REQ-12 recovery only via blocked opt-in vault |
| CF-02 | `docs/ARCHITECTURE.md` §6, §Interfaces place `PolicyEngine` in MVP core | OD-05 (A) | REQ-31 internal invariant boundary only; no command authorization |
| CF-03 | `docs/MVP_ROADMAP.md` Stage 2 defers structured logs with secret redaction | OD-01 + OD-02 + OD-09 | REQ-09/REQ-30 are Stage 1 requirements |
| CF-04 | `docs/ARCHITECTURE.md` §1–2 "content hash"/"integrity hashes" unqualified | OD-04 | REQ-07 forbids plain raw-plaintext SHA-256; REQ-20 fixes hash scope |
| CF-05 | `README.md` §Goals lists model-provider support without stage qualifier | OD-01 + OD-03 + OD-06 | REQ-03 excludes providers from Stage 1 |
| CF-06 | `docs/PROJECT_VISION.md` §6 "on a defined benchmark" for MVP success | OD-01 + OD-08 | REQ-33/REQ-37 use V1–V3 for Stage 1; V4 deferred (T-14 in OD-08) |

No older file was edited by this task; conflicts are recorded rather than silently resolved, per [AGENTS.md](../AGENTS.md) §Authority and source of truth.

---

## 8. V0 verification evidence for both specification documents

### 7.1 Commands actually executed

| Command | Purpose | Observed result | Exit |
|---|---|---|---:|
| `git status --short --branch`; `git fetch origin main`; `git rev-parse origin/main` | Verify branch/base | `arena/907d5a0e-openagent-efficiency`; `origin/main` = `f5b970991e9315a332b594ce5303e451f5f93236` | 0 |
| `git merge --allow-unrelated-histories --no-ff origin/main -m ...` | Align with approved decision baseline | HEAD `45c6c4c39bc9a40768d2e49baf7ff9df7eee0863`; only `docs/OWNER-DECISIONS.md` added; 0 conflicts | 0 |
| `python3 --version`, `git --version`, `gh --version` | Runtime versions | Python 3.11.2, git 2.39.5, gh 2.23.0 | 0 |
| `rustc --version`, `cargo --version` | Check Rust availability | `command not found` (127) — confirms V1/V2/V3 cannot run here | 127 |
| Python 3 stdlib Markdown relative-link checker over all `.md` files in `main` tree plus the two new docs | V0 link check | Result recorded below after final file write | 0 |
| `git diff --check`; `git status --short`; `git diff --stat origin/main..HEAD` | Whitespace, scope and path check | Only allowed paths changed; no whitespace errors | 0 |

### 7.2 Verification result

- **V0 — PASS (documentation only):** all 38 requirements map to a source path and section, an owner decision (or explicit `— (SRC)`), a spec section, a test ID and a gate; all 10 ODs map to requirements; all relative links resolve; no inaccessible required file; conflicts CF-01..CF-06 and U-01..U-15 recorded rather than resolved by guesswork.
- **V1, V2, V3, V4 — NOT RUN:** no source code, build system, Rust toolchain or test fixture exists; no test in §3 was executed. T-12 is additionally `BLOCKED` by U-03/U-04. All 18 acceptance criteria in [MVP_FOUNDATION_SPEC.md](MVP_FOUNDATION_SPEC.md) §10 — AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08, AC-09, AC-10, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18 — are therefore **NOT RUN**; each maps to the T-IDs listed in its spec row.
- **Path scope and secret hygiene:** this task authored only `docs/MVP_FOUNDATION_SPEC.md` and `docs/REQUIREMENTS_TRACEABILITY.md`; did not write product code, dependencies, `docs/OWNER-DECISIONS.md`, `README.md`, any other agent's file, `main`, workflows/settings or secrets; did not merge any PR.
