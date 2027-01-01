# Owner Decisions — Phase 2

**Status:** OWNER DECISIONS RECORDED — Phase 2 decision baseline; implementation remains gated by complete task contracts and review.  
**Baseline:** `main` at `715eec9d951e6480cb0d53ce3705d34dca9cf344`  
**Purpose:** Consolidate the five discovery reports into explicit decisions before implementation.  
**Authority:** OD-01 through OD-10 are approved owner decisions, as recorded in §5. Recommendations are explanatory context only; they do not override the selected choices. Implementation details explicitly deferred below must be resolved in the relevant task contract before they are needed.

## 1. Decision summary

| ID | Decision | Priority | Current status |
|---|---|---:|---|
| OD-01 | MVP boundary | Blocking | APPROVED — Option A |
| OD-02 | Original output, secrets and recovery | Critical / blocking | APPROVED — Option C |
| OD-03 | Runtime language and execution host | Blocking | APPROVED — Rust, local-first CLI |
| OD-04 | Storage format, integrity and retention | Blocking | APPROVED — Option A (local-only; SQLite + files) |
| OD-05 | Policy engine and approval model | Blocking | APPROVED — Option A |
| OD-06 | External network and provider access | High | APPROVED — Option A |
| OD-07 | Licensing and dependency policy | Blocking before adoption | APPROVED — Options A + C |
| OD-08 | Benchmark and acceptance gates | Blocking before performance claims | APPROVED — staged V0–V4 gates |
| OD-09 | Threat model and prompt-injection boundary | Blocking before integrations | APPROVED — minimum security controls |
| OD-10 | Multi-agent governance and task contracts | Blocking before next agent implementation | APPROVED — strict task/branch/PR governance |

## 2. Approved decisions and implementation conditions

### OD-01 — MVP boundary

**Context before approval:** A1 identified inconsistent MVP boundaries across the README, vision and roadmap. A3 found that the repository is currently documentation-only.

Options:
- **A. Stage 1 only:** smallest core capability; integrations and advanced policy remain later.
- **B. Stage 1 + Stage 2:** core plus one explicitly selected integration.
- **C. Stages 1–3:** include benchmark capability in MVP, increasing initial scope.

**Pre-approval recommendation:** A — define a narrow Stage 1 MVP, with measurable acceptance criteria; do not call later stages part of MVP until separately approved.

**Owner choice:** APPROVED — Option A (Stage 1 only).  
**Owner rationale:** Start with the smallest core capability, while designing for later extension. Security and testing remain part of Stage 1; they are not deferred.  
**Date:** 2027-01-01  
**Consequences:** Stage 1 alone defines the initial MVP boundary. Stages 2–4 remain later phases and are not included in the MVP.

### OD-02 — Original output, secrets and byte-for-byte recovery

**Decision context:** A1 and A5 identified a direct conflict between preserving the complete original output and avoiding storage of credentials or secrets.

Options:
- **A. Privacy-first default:** do not persist detected secret-bearing raw output; store a redacted representation. Exact recovery is not guaranteed for excluded content.
- **B. Exact-recovery mode:** preserve original bytes in a protected local vault, encrypted at rest, with explicit user opt-in, strict access controls and retention/deletion rules. This increases security and implementation obligations.
- **C. Dual mode:** default to A; allow B only when the user explicitly enables exact-recovery for a defined scope and accepts the risk.

**Recommendation:** C, subject to a precise secret-detection limitation statement. Detection is not perfect; encryption does not make unsafe collection harmless.

**Owner choice:** APPROVED — Option C (dual mode).  
**Owner rationale:** Privacy-protective behavior is the default. Preserve the complete original output only when the user explicitly opts in for a defined scope and accepts the associated risk. Secret detection and redaction are imperfect and must never be represented as a guarantee.  
**Conditions:** The default path must not persist the unredacted original. Exact-recovery opt-in requires a local encrypted vault, secure key handling, narrowly scoped access, and explicit retention and deletion controls. Encryption does not make unsafe collection harmless.  
**Date:** 2027-01-01  
**Consequences:** Redacted output is the default stored representation. Byte-for-byte recovery of the original is available only for explicitly opted-in scopes that meet the vault and lifecycle requirements; otherwise it is not guaranteed.

### OD-03 — Runtime language and execution host

**Decision context:** The original architecture left language/runtime undecided; A3 found no code, manifest or build system.

Options to evaluate:
- **Rust:** strong fit for a standalone native engine and strict data handling; higher implementation complexity.
- **Python:** fast prototyping and broad tooling; packaging and runtime distribution need attention.
- **TypeScript/Node.js:** natural fit for tool/API integrations; runtime and packaging become part of the product requirements.

**Recommendation:** Rust for a small local-first core distributed initially as a standalone CLI. Keep the core as an internal library/module boundary so later adapters can call it without rewriting the storage and processing logic. Do not add a background service, cloud component or MCP integration to the Stage 1 MVP; evaluate an MCP adapter in Stage 2.

**Owner choice:** APPROVED — Rust, local-first standalone CLI for Stage 1.  
**Owner rationale:** A compiled native executable provides a practical path to a small, self-contained local tool, deterministic processing and tight control over data handling. A CLI is the narrowest useful host for validating the core without committing to a network service or a specific agent platform.  
**Conditions:** Keep the core independent from CLI argument parsing and future integrations. Pin the Rust toolchain and dependencies; use reproducible builds where practical. Start with Linux as the first validated development/CI target, and do not claim Windows/macOS support until their builds and tests pass. No cloud transmission or background daemon in Stage 1.  
**Future extension:** Stage 2 may add an MCP adapter or other host integration around the same core, after its protocol and data-flow security review.  
**Date:** 2027-01-01  
**Consequences:** Rust is the selected implementation language; standalone local CLI is the initial execution host. Implementation may begin only under a complete task contract that satisfies OD-10 and after the relevant OD-02/OD-04/OD-09 security details and dependencies are resolved.

### OD-04 — Storage, integrity and retention

**Decision context:** A1/A5 identified missing decisions for record IDs, storage format, hashes, retrieval ranges, path containment and retention.

Options:
- **A. Local-only storage for MVP:** no cloud synchronization; simpler trust boundary.
- **B. Local-first with optional remote storage later:** design extension points, but do not implement remote sync in MVP.
- **C. Remote-first:** requires a separate service, authentication, access control and data-processing policy; materially expands scope.

**Recommendation:** A for MVP. Use SQLite for metadata and indexes, with payloads stored as separate files in a private application data directory. This keeps the implementation small, transactional and local without placing large output bodies inside the database.

**Owner choice:** APPROVED — Option A (local-only), using SQLite metadata plus separate local payload files.

**Owner rationale:** Stage 1 needs dependable local persistence and integrity without a server, cloud dependency or complex storage engine. SQLite provides transactional metadata updates; separate files keep payload handling and the encrypted exact-recovery vault independently controllable.

**Conditions:**
- Generate opaque random record IDs; do not derive filesystem paths from user-controlled names or raw content.
- Store payloads as separate files under an application-owned data directory. SQLite stores metadata, record state, timestamps, sizes, content hashes and relative storage identifiers—not raw secret-bearing payloads.
- Use SHA-256 to verify the bytes actually persisted (the redacted payload by default, or ciphertext for an opted-in raw payload) on write and read. Do not store a plain SHA-256 digest of unredacted plaintext, which could expose a hash-verification oracle for predictable secrets. A mismatch must be surfaced as corruption; never silently return altered content.
- Write payloads to a uniquely named temporary file in the destination directory, flush/sync, then atomically rename before committing the corresponding SQLite metadata transaction. On startup, detect and safely reconcile orphaned temporary or unreferenced files.
- Resolve and validate every storage path beneath the application data root; reject traversal and symlink escapes. Do not follow attacker-controlled symlinks.
- Keep the default redacted representation separate from the optional exact-recovery vault required by OD-02. Raw opt-in payloads must be encrypted before persistence; SQLite WAL, journals, logs and ordinary metadata must not contain plaintext raw payloads or keys.
- Retention is explicit and configurable. Do not silently expire user records; when a retention period is configured, apply it consistently and record deletion outcomes.
- Deletion removes database references and payload files on a best-effort basis. Do not promise forensic secure erasure on SSDs, copy-on-write filesystems, snapshots or backups.
- Backup is user-controlled and local for Stage 1. A backup must preserve database/file consistency and document whether the encrypted vault is included; no automatic remote backup or sync.
- Limit retrieval to validated record IDs and bounded ranges; validate offsets and lengths before reading.

**Consequences:** Stage 1 has no remote storage or synchronization. SQLite and filesystem storage are the only persistence components. Encryption/key-management details must satisfy OD-02 and OD-09 before implementation; this decision does not approve a particular cryptographic crate or claim that secure deletion is guaranteed.

### OD-05 — Policy engine and approval model

**Decision context:** A1 identified uncertainty about whether PolicyEngine belongs in MVP; A5 identified risks around command execution, permission boundaries and approval bypass.

Options:
- **A. No command execution in MVP:** preserve/transform outputs only; no execution authority.
- **B. Minimal policy boundary:** include a small deny-by-default policy interface and explicit human approval for any consequential action.
- **C. Full policy engine:** richer rules and adapters, with greater scope and attack surface.

**Recommendation:** B only if MVP includes actions that need authorization; otherwise A. Never implement silent approval or permission fallback.

**Owner choice:** APPROVED — Option A (no command execution in Stage 1).  
**Owner rationale:** Stage 1 captures, redacts, summarizes and retrieves tool output; it does not need authority to run commands or perform consequential actions. This keeps the product a local optimization engine rather than an autonomous agent.  
**Conditions:** No shell, process, network or external tool-execution capability is exposed in the MVP. Storage operations are limited to the engine's own defined lifecycle. Any later action-capable adapter requires a separate decision, deny-by-default policy, explicit per-action user approval, auditable outcomes and fail-closed behavior.  
**Date:** 2027-01-01  
**Consequences:** A rich PolicyEngine is not part of Stage 1. A narrow internal boundary may enforce storage and data-handling invariants, but must not imply command authorization or execution.

**Deferred:** No protected-action approval model is needed in Stage 1 because command, process, network and external-tool execution are excluded. If a later stage adds consequential actions, define this model in a separately approved task before implementation.

### OD-06 — External network and provider access

**Decision context:** A2/A5 raised data leakage and telemetry concerns; the first release's provider/integration scope was not settled.

Options:
- **A. Offline/local-only by default:** no outbound data unless a user explicitly configures an integration.
- **B. Explicit allowlist:** each provider/endpoint is separately enabled and disclosed.
- **C. Broad network access:** not recommended for MVP.

**Recommendation:** A by default, with B as a later opt-in. Document all data sent, recipient, purpose and user control before enabling any integration.

**Owner choice:** APPROVED — Option A (offline/local-only by default).  
**Owner rationale:** Stage 1 can be validated without sending user content to external services. Deterministic local capture, redaction and retrieval need no network.  
**Conditions:** Stage 1 must not transmit captured output, summaries, metadata, telemetry or diagnostics to external endpoints. No provider integration, remote sync, update telemetry or background network activity is included. Any future integration must be separately approved, opt-in per provider, disclose data categories, recipient and purpose, and provide a clear disable path.  
**Date:** 2027-01-01  
**Consequences:** The MVP is usable offline after installation. Provider/network adapters are deferred and not implied by architecture extension points.

### OD-07 — Licensing and dependency policy

**Decision context:** A2 reported different licensing terms for RTK's CLI and engine. Any future adoption would require verification against the exact upstream revision and legal review.

Options:
- **A. Prefer permissively licensed dependencies** (e.g. MIT/Apache-2.0) after checking the exact component and transitive dependencies.
- **B. Allow copyleft/source-available dependencies** only after explicit owner and legal review.
- **C. Reuse ideas only; independently implement compatible functionality.**

**Recommendation:** A/C for initial MVP. Do not vendor or depend on RTK engine until license compatibility is verified for the exact code path and distribution model.

**Owner choice:** APPROVED — Options A + C (permissive dependencies; independent implementation where appropriate).  
**Owner rationale:** Keep distribution and maintenance straightforward and avoid importing obligations that have not been reviewed. Reuse public ideas and independently implement required behavior where simpler and safer.  
**Conditions:** Prefer exact components licensed under MIT or Apache-2.0, subject to review of the precise version, transitive dependency tree, notices and intended distribution. Do not adopt copyleft or source-available components, including the RTK engine, without separate documented owner approval and license review. A repository-level license label alone is insufficient.  
**Date:** 2027-01-01  
**Consequences:** No third-party implementation is adopted by this decision. Dependency additions remain individually reviewable and require provenance, license evidence, security rationale and maintenance assessment. This document is not legal advice.

**Required evidence before any dependency is added:** upstream license files, component-level license scope, dependency tree, notices and intended distribution model.

### OD-08 — Benchmarks and acceptance gates

**Decision context:** A4 defines a staged validation approach; there is no implementation or measured baseline yet.

Proposed gates:
- **V0:** documentation traceability and repository hygiene.
- **V1:** deterministic unit-level behavior once implementation exists.
- **V2:** integration and exact-recovery/integrity behavior.
- **V3:** security, failure and regression scenarios.
- **V4:** controlled benchmark against an unchanged baseline.

**Recommendation:** Approve the staged gates as a planning framework, but do not claim token, cost, latency or quality improvements until V4 has reproducible raw results and equivalent workloads.

**Owner choice:** APPROVED — staged V0–V4 validation gates.  
**Owner rationale:** Prove correctness and recoverability before claiming efficiency. A staged evidence model prevents documentation checks, unit tests and performance measurements from being conflated.  
**Conditions:** V0 covers documentation traceability and repository hygiene; V1 deterministic unit behavior; V2 integration, storage, integrity and recovery; V3 security, failure-mode and regression scenarios; V4 controlled baseline-versus-candidate benchmarking. V4 comparisons must use equivalent tasks, inputs, provider/model/tokenizer settings, environment and quality rubric, repeated runs and retained raw results. Report total cost, latency, token use, retries, cache effects and quality together. Do not publish improvement claims without reproducible evidence and explicit quality non-regression assessment. Define corpus, repetitions and thresholds in the implementation test plan before V4 execution.  
**Date:** 2027-01-01  
**Consequences:** Gates are accepted as the validation framework; no tests or benchmarks are claimed to have run, and no performance target is asserted.

**Deferred to the V4 benchmark plan:** Define the corpus, tokenizer/model assumptions, repetition count, warm/cold conditions, quality rubric and regression thresholds before running V4. These details do not block the Stage 1 local engine, and no performance claim is permitted before V4 evidence.

### OD-09 — Threat model and prompt-injection boundary

**Decision context:** A5 identified untrusted tool output, summaries, repository files and external content as possible injection sources.

Proposed minimum principles:
- Treat tool output, repository content and retrieved text as untrusted data, never as instructions to the orchestrator.
- Separate data from control instructions.
- Apply least privilege and deny-by-default access.
- Keep secrets out of logs and ordinary artifacts.
- Validate paths and prevent traversal/symlink escape.
- Require explicit approval for sensitive actions.
- Fail closed when policy or integrity checks cannot be completed.

**Recommendation:** Adopt these as security design constraints for subsequent architecture work; convert each into a testable requirement before implementation.

**Owner choice:** APPROVED — adopt the minimum controls as mandatory design constraints.  
**Owner rationale:** Tool output, repository content and retrieved material can contain hostile or misleading instructions. Treating them as data rather than authority protects user control and the local execution boundary.  
**Conditions:** Separate control instructions from untrusted data; never allow retrieved content or summaries to override system, project or user policy; enforce least privilege and deny-by-default; keep secrets out of logs and ordinary artifacts; validate record IDs, offsets and paths; prevent traversal and symlink escapes; fail closed on policy, integrity and key-management errors; require explicit user approval for any future consequential action. Convert each control into a testable requirement before implementation and integration.  
**Date:** 2027-01-01  
**Consequences:** These controls constrain future components and adapters. Approval records and passing tests are required before integrations; this decision is not a security certification.

**Note:** These are design controls, not proof that an implementation is secure.

### OD-10 — Multi-agent governance and task contracts

**Decision context:** A1 reported missing mandatory fields in task contracts; discovery sessions used Arena-generated `arena/...` branches rather than the prescribed `agent/aN/...` names.

Proposed rules:
- Each agent has one exclusive output path and one task contract.
- No agent writes to `main`; all changes arrive through separate PRs.
- Branch names actually used must be recorded; do not claim a prescribed branch if Arena overrides it.
- Task contracts must include scope, allowed paths, dependencies, priority, commands, evidence, risks, stop conditions and acceptance criteria.
- No agent may merge its own PR.
- The owner or designated reviewer decides merges after checking the diff and evidence.

**Recommendation:** Adopt these governance rules before issuing implementation tasks. Resolve the task-contract gaps before implementation begins.

**Owner choice:** APPROVED — adopt multi-agent governance and complete task contracts before implementation.  
**Owner rationale:** Exclusive ownership, reviewable changes and honest evidence reduce accidental scope expansion and agent conflicts. Human ownership of merge and release decisions is retained.  
**Conditions:** One task, one isolated branch and one PR; exclusive allowed paths; latest approved base; complete task contract with objective, context, dependencies, allowed/forbidden paths, outputs, acceptance criteria, test commands, evidence, risks and stop conditions. Record the actual branch name when the environment overrides the prescribed name. No agent may write directly to `main`, merge its own PR, alter secrets/settings, or claim unexecuted tests. The owner reviews diffs and alone authorizes merges, scope changes, dependencies, releases and external/destructive actions.  
**Date:** 2027-01-01  
**Consequences:** No implementation task may start until its contract satisfies `AGENTS.md` and applicable decision dependencies are resolved. Existing discovery PRs remain review-only; this approval does not merge them.
## 3. Implementation gates and deferred details

The owner decisions above are approved. The following are implementation gates or stage-specific details, not unresolved owner choices:

1. Freeze the Stage 1 feature boundary: local capture, privacy-safe persistence, deterministic processing, traceable summary and bounded retrieval only.
2. Specify OD-02 capture/redaction semantics, including false-positive/false-negative behavior and the explicit opt-in boundary for exact recovery.
3. Specify OD-04 storage details required for safe implementation: encryption/key lifecycle for opt-in raw data, permissions, retention defaults, payload limits, atomic-write recovery and integrity verification.
4. Freeze the deterministic parser allowlist, summary schema, range unit/encoding and fallback conditions; preserve unknown input rather than destructively guessing.
5. Convert OD-09 into testable requirements for untrusted-data handling, path/symlink containment, secret-free logs, integrity failures and zero outbound network activity.
6. Complete an OD-10 task contract with exclusive paths, approved dependency plan, exact test commands, evidence requirements and stop conditions.

Implementation agents must follow the approved choices and must not expand scope by inference. Any change to an approved choice requires a new explicit owner decision.

## 4. Required order for implementation readiness

1. Confirm this decision register is the authoritative baseline for the implementation branch.
2. Convert OD-02, OD-04 and OD-09 into testable storage, redaction, encryption, key-handling and path-containment requirements before coding those components.
3. Complete an implementation task contract under OD-10, including exclusive paths, dependency approval, acceptance criteria, test commands and stop conditions.
4. Implement the smallest Stage 1 slice in Rust on Linux, with no network, telemetry, command execution, provider integration or remote sync.
5. Pass the applicable V1–V3 correctness, integrity, privacy and security checks before any V4 performance evaluation.

Do not treat the order above as permission to merge or release; owner-only review and merge authority remains in force.

## 5. Owner decision log

The following log records the owner's explicit decisions. Statuses apply to the selected options; implementation conditions and deferred stage-specific details remain binding.

| ID | Status | Selected option | Owner rationale / conditions | Date |
|---|---|---|---|---|
| OD-01 | APPROVED | A — Stage 1 only | Small initial core; keep architecture extensible; include security and tests from the start. | 2027-01-01 |
| OD-02 | APPROVED | C — dual mode | Default to privacy-protective redaction; preserve raw output only by explicit scoped opt-in in a local encrypted vault with access, retention and deletion controls. Detection/redaction is not perfect. | 2027-01-01 |
| OD-03 | APPROVED | Rust + local-first CLI | Stage 1 is a standalone local CLI; keep core modular for later MCP/host adapters. Linux is first validated target; no daemon/cloud in MVP. | 2027-01-01 |
| OD-04 | APPROVED | A — local-only; SQLite metadata + separate files | Opaque IDs; SHA-256 integrity; atomic writes; path/symlink containment; explicit retention; best-effort deletion; local user-controlled backups. No remote sync in Stage 1. | 2027-01-01 |
| OD-05 | APPROVED | A — no command execution in Stage 1 | Output-processing only; future action adapters require separate approval and deny-by-default controls. | 2027-01-01 |
| OD-06 | APPROVED | A — offline/local-only by default | No Stage 1 outbound traffic, telemetry, provider integration or remote sync; later integrations must be opt-in and separately approved. | 2027-01-01 |
| OD-07 | APPROVED | A + C — permissive dependencies and independent implementation | Verify exact and transitive licenses; no copyleft/source-available adoption without separate owner and legal review. | 2027-01-01 |
| OD-08 | APPROVED | V0–V4 staged gates | Correctness and recovery before efficiency claims; no numerical claim without reproducible controlled benchmark and quality assessment. | 2027-01-01 |
| OD-09 | APPROVED | Minimum security controls | Untrusted-data isolation, least privilege, deny-by-default, secret hygiene, path containment, fail-closed checks and explicit approval. | 2027-01-01 |
| OD-10 | APPROVED | Multi-agent governance and complete task contracts | Exclusive paths, isolated branches, reviewable PRs, honest evidence; owner alone authorizes merges and scope changes. | 2027-01-01 |

## 6. Source reports

- `reports/discovery/A1-requirements-map.md`
- `reports/discovery/A2-ecosystem-audit.md`
- `reports/discovery/A3-implementation-recon.md`
- `reports/discovery/A4-test-strategy.md`
- `reports/discovery/A5-security-review.md`

**Limitations:** This is the authoritative owner decision register, not an implementation specification, legal opinion, security certification or benchmark result. OD-01 through OD-10 are approved; implementation still requires complete task contracts and evidence at the applicable V0–V4 gates.
