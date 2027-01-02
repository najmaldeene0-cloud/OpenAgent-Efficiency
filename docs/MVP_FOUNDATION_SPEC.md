# MVP Foundation Specification — Stage 1

| Field | Value |
|---|---|
| Document owner / role | A1 — MVP Foundation Specification Engineer |
| Task | TASK A1 — MVP Foundation Specification Engineer (Stage 1 executable specification) |
| Status | SPECIFICATION COMPLETE FOR OWNER REVIEW — **implementation still gated** by complete task contracts (OD-10) and unresolved implementation details (§9) |
| Authoritative decision baseline | [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md) — OD-01 through OD-10, approved 2027-01-01, merged via PR #7 at `f5b970991e9315a332b594ce5303e451f5f93236` |
| Working branch (Arena session-fixed) | `arena/907d5a0e-openagent-efficiency` (isolated from `main`; see §1.3) |
| Verification level | **V0 — PASS** for documentation consistency, links and traceability only. **V1/V2/V3/V4 = NOT RUN** (no implementation, build or tests exist). No performance, token-saving, compatibility or security certification claim is made. |
| Companion document | [docs/REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md) |

---

## 1. Source-state verification and authority hierarchy

### 1.1 What was read and verified to exist

Read in full before authoring: [AGENTS.md](../AGENTS.md), [README.md](../README.md), [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md), [docs/ARCHITECTURE.md](ARCHITECTURE.md), [docs/MVP_ROADMAP.md](MVP_ROADMAP.md), [docs/SECURITY.md](SECURITY.md). Also inspected for context: [CONTRIBUTING.md](../CONTRIBUTING.md), [docs/PROJECT_VISION.md](PROJECT_VISION.md), [docs/BENCHMARK_PLAN.md](BENCHMARK_PLAN.md), [docs/FEATURE_MATRIX.md](FEATURE_MATRIX.md), [docs/LICENSE_REVIEW.md](LICENSE_REVIEW.md), [docs/REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md), [docs/ARENA_TEAM_PLAYBOOK.md](ARENA_TEAM_PLAYBOOK.md), [docs/ARENA_TASK_TEMPLATE.md](ARENA_TASK_TEMPLATE.md), [docs/ARENA_ROLE_PROMPTS.md](ARENA_ROLE_PROMPTS.md), and `TASKS/TASK-001..005-*.md`.

The merged `main` (`f5b9709`) contains 20 files, all Markdown. There is **no product source code, manifest, build system, test harness, CI configuration, or `LICENSE` file**. This matches [README.md](../README.md) ("planning documents, not a working product").

### 1.2 Strict separation of evidence classes

| Class | Items | Authority for this spec |
|---|---|---|
| **A. Approved and merged** | [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md) (OD-01..OD-10, PR #7 `f5b9709`), plus the 19 pre-existing planning/governance files on `main` | **Binding.** OD-01..OD-10 override any conflicting wording in the older planning documents. |
| **B. Unmerged discovery reports on open PRs** (read-only context, **not** approved requirements) | PR #2 `reports/discovery/A1-requirements-map.md` (`arena/907d5a0e-openagent-efficiency`); PR #3 `reports/discovery/A2-ecosystem-audit.md` (`arena/de1684f5-openagent-efficiency`); PR #4 `reports/discovery/A3-implementation-recon.md` (`arena/1746d88f-openagent-efficiency`); PR #5 `reports/discovery/A4-test-strategy.md` (`arena/92b5974a-openagent-efficiency`); PR #6 `reports/discovery/A5-security-review.md` (`arena/d9e0d6eb-openagent-efficiency`) | **Context only.** Quoted in this spec only where OWNER-DECISIONS.md explicitly cites their findings (e.g. OD-01/02/03/04/05/07/08/09/10 decision contexts). Their own recommendations, `DEC-*`, `SEC-D-*`, `D*` and `G*` registers are **not** owner-approved and are not treated as requirements. |
| **C. Proposals not adopted by the owner** | OD options not selected (OD-01 B/C; OD-02 A as sole mode; OD-05 B/C; OD-06 B/C; OD-07 B alone); Stage 2 MCP adapter / hook integrations / provider adapters / Windows-macOS-Android support / UI / V4 benchmark execution; third-party reuse of RTK engine or any other candidate; A4 `DEC-01..09`; A5 `SEC-D-01..10`; A3 `D1..D10`; A2 candidate recommendations | **Explicitly out of scope.** Listed here so they cannot be reintroduced by inference. |

### 1.3 Branch and repository-state observations (reported, not silently resolved)

- The Arena session branch is fixed to `arena/907d5a0e-openagent-efficiency`, which differs from the `agent/a1/...` pattern in [AGENTS.md](../AGENTS.md) and [docs/ARENA_TEAM_PLAYBOOK.md](ARENA_TEAM_PLAYBOOK.md) §4, and is already the head of open PR #2. Per session rules this work stays on that isolated branch; no branch was switched, created or renamed, and `main` was not written to. **The owner must decide how PR #2 and this new specification are reviewed separately** (see §12).
- **Repository history anomaly:** `origin/main` at `f5b9709` has its `parent 715eec9...` line positioned after the `gpgsig` header, so Git parses `f5b9709` as an unrelated root commit (`git merge origin/main` fails with "refusing to merge unrelated histories"; merging required `--allow-unrelated-histories`). The tree content is consistent (only `docs/OWNER-DECISIONS.md` added relative to `715eec9`). This is a **repository-history defect to report to the owner**, not something this task may repair.

### 1.4 Labelling convention used throughout

- `[OD-xx]` — binding approved owner decision in [docs/OWNER-DECISIONS.md](OWNER-DECISIONS.md).
- `[SRC]` — requirement stated in a merged planning document, consistent with OD-01..OD-10.
- `[SPEC]` — concrete implementation-level rule derived by A1 to make the OD executable. It is a specification proposal that **must be ratified in the implementation task contract** under OD-10 before coding; it is not a new owner decision.
- `[UNRESOLVED]` — detail deferred by OWNER-DECISIONS.md §3 to a later task contract; no value is guessed here (§9).
- `[CONFLICT]` — older merged documentation statement superseded by an OD; recorded in §1.5, not silently edited.

### 1.5 Conflicts between older documents and approved decisions (OD prevails; files not edited)

| # | Older merged document statement | Superseding approved decision | Consequence for Stage 1 |
|---|---|---|---|
| CF-01 | [README.md](../README.md) "stores the full original"; [PROJECT_VISION.md](PROJECT_VISION.md) §6.1 "recovered byte-for-byte"; [ARCHITECTURE.md](ARCHITECTURE.md) §2 "Stores original output locally" | **OD-02 (Option C)**: redacted representation is the default persisted payload; byte-for-byte recovery only via explicit scoped opt-in to an encrypted vault | Default Stage 1 storage is **redacted-only**; recovery guarantee applies to the persisted redacted bytes, not to unredacted originals. |
| CF-02 | [ARCHITECTURE.md](ARCHITECTURE.md) §6 and §Interfaces: `PolicyEngine` is one of seven core modules and a stable interface | **OD-05 (Option A)**: no command execution in Stage 1; rich PolicyEngine deferred; only a narrow internal boundary may enforce storage/data-handling invariants | No action/command authorization API in Stage 1; internal invariant checks are not a policy engine for consequential actions. |
| CF-03 | [docs/MVP_ROADMAP.md](MVP_ROADMAP.md) Stage 2: "structured logs with secret redaction" | **OD-01** (security and testing are part of Stage 1, not deferred) + **OD-02/OD-09** (redaction-first, secret-free logs) | Redaction and secret-free logging are **Stage 1 requirements**, not Stage 2 deferrals. |
| CF-04 | [docs/ARCHITECTURE.md](ARCHITECTURE.md) §1 "content hash" and §2 "integrity hashes" without algorithm or coverage | **OD-04**: SHA-256 over persisted bytes only; **never** a plain SHA-256 digest of unredacted plaintext | Hash scheme is fixed by OD-04; no raw-plaintext digest may be captured, logged or stored. |
| CF-05 | [README.md](../README.md) §Goals lists optional local/external model providers without a stage qualifier; [ARCHITECTURE.md](ARCHITECTURE.md) §Interfaces `ModelAdapter (later milestone)` | **OD-01 + OD-03 + OD-06**: Stage 1 only; no provider integration, network or daemon | Model adapters are out of Stage 1 entirely. |
| CF-06 | [docs/MVP_ROADMAP.md](MVP_ROADMAP.md) Stage 1 "Add unit tests for truncation, encoding, large output, and corruption" and [docs/PROJECT_VISION.md](PROJECT_VISION.md) §6 "on a defined benchmark" | **OD-01 (Option A) + OD-08**: Stage 1 includes security and testing at V1–V3; V4 controlled benchmarking is a separate later gate whose corpus/thresholds are deferred | Stage 1 acceptance uses V1–V3 testable criteria; no V4 savings claim is made or required to finish Stage 1. |

---

## 2. Stage 1 boundary: in scope and out of scope

### 2.1 In scope (binding: OD-01, OD-02, OD-03, OD-04, OD-05, OD-06, OD-07, OD-08, OD-09, OD-10)

1. **Capture** of externally supplied tool output bytes with minimal metadata `[OD-01][SRC]`.
2. **Redaction-first** privacy gate over captured content before any persistence, processing, summary generation, or logging; default persisted representation is the redacted payload `[OD-02][OD-09]`.
3. **Deterministic local processing** of declared known formats and non-destructive handling of unknown input, producing a **structured, reversible summary with references** into the persisted redacted artifact `[OD-01][SRC]`.
4. **Local-only storage**: SQLite metadata + separate payload files in a private application-owned data directory, opaque random record IDs, SHA-256 integrity, atomic writes, path/symlink containment, explicit retention/deletion, restrictive permissions `[OD-04][OD-09]`.
5. **Bounded targeted retrieval**: exact ordered ranges or the full persisted redacted artifact, with integrity verification and explicit missing/truncated/corruption signals `[OD-04][SRC]`.
6. **Conditional exact-recovery vault** (dual mode): explicitly opted-in, narrowly scoped, encrypted local vault with secure key handling and explicit retention/deletion — **implementation blocked** until the encryption/key lifecycle is specified (§9, U-04) `[OD-02][OD-04]`.
7. **Standalone local CLI on Linux as first validated target**, with a core library boundary independent of CLI argument parsing `[OD-03]`.
8. **Stage 1 security controls and V1–V3 verification** (deterministic unit, integration/integrity/recovery, security/failure/regression), with no V4 performance assertion `[OD-01][OD-08][OD-09]`.

### 2.2 Out of scope for Stage 1 (explicit exclusions)

- Stages 2–4 of [docs/MVP_ROADMAP.md](MVP_ROADMAP.md): CLI integration with a real external tool workflow, MCP adapter or host hooks, one real-tool integration, provider adapters (local or external), configuration-driven structured production logging beyond Stage 1 secret-free diagnostics, model routing `[OD-01][OD-03][OD-06]`.
- Stage 5: Windows/macOS packaging claims, Android feasibility prototype, user-facing UI `[OD-01][OD-03]`.
- Any shell, process, command, privileged, network or external-tool execution; background daemon; cloud or remote storage/sync; telemetry or update checks `[OD-03][OD-05][OD-06]`.
- Full `PolicyEngine`, consequential-action approval model, or approval ledger `[OD-05]`.
- Autonomous handling of retrieved/summarized text as instructions `[OD-09]`.
- V4 controlled benchmarks, numerical token/cost/latency/savings assertions, or production-readiness labelling `[OD-08]`.
- Adoption of any third-party implementation (including RTK engine or any candidate in [docs/REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md)), and any unapproved dependency `[OD-07]`.
- Forensic secure erasure guarantees on SSDs, copy-on-write filesystems, snapshots or backups `[OD-04]`.

---

## 3. Core MVP functions and I/O contract

### 3.1 Functional inventory

| Function | Responsibility | Traceability |
|---|---|---|
| `F1 Capture` | Accept untrusted output bytes plus declared metadata; bind them into one capture record without executing anything or contacting the network | REQ-05, REQ-06, REQ-07 |
| `F2 Redact` | Detect and replace likely secrets **before** any persistence, processing, logging or summary; emit a redaction report without secret values | REQ-08..REQ-11 |
| `F3 Process` | Deterministically parse declared known formats; extract structured facts and source references; never aggressively discard unknown text | REQ-13, REQ-14 |
| `F4 Summarize` | Emit a compact structured reversible summary bound to the persisted artifact's hash, ID and ranges; preserve required signals; fall back visibly on ambiguity/failure | REQ-15..REQ-17 |
| `F5 Store` | Persist redacted payload files + SQLite metadata atomically, with opaque IDs, SHA-256 integrity, containment, retention and deletion | REQ-18..REQ-26 |
| `F6 Retrieve` | Return exact ordered byte ranges or full persisted payload for a validated record ID, verifying integrity and signalling missing/truncated content | REQ-27..REQ-29 |
| `F7 Optional Exact-Recovery Vault` | Conditionally preserve raw bytes encrypted at rest for an explicitly opted-in scope (blocked pending key lifecycle) | REQ-12 |
| `F8 Local Diagnostics` | Emit secret-free structured diagnostics and failure reasons; no secrets, no network | REQ-30, REQ-09 |

### 3.2 Input contract `[SPEC]`

A capture request supplies:

| Field | Type / semantics | Constraint |
|---|---|---|
| `output_bytes` | Arbitrary byte stream (untrusted data, never control instructions) | Subject to the payload limit U-06; no transcoding on capture |
| `exit_status` | Integer supplied by the caller (not inferred from text) | Preserved verbatim into metadata and summary; never fabricated |
| `captured_at` | Timestamp | Stored in metadata |
| `working_directory_id` | Opaque identifier or redactable label supplied by caller | Must not leak unnecessary private paths (OD-09); exact minimization rule is U-11 |
| `format_hint` (optional) | Declared format tag from the approved allowlist | Only selects a deterministic parser; never grants authority to input |

**Capture prohibition:** the engine does **not** run a command to produce `output_bytes`; the caller supplies already-produced output `[OD-05]`. No plain SHA-256 digest of unredacted `output_bytes` is computed for storage, metadata or logs `[OD-04]`.

### 3.3 Output contract `[SPEC]`

| Output | Content |
|---|---|
| Capture result | Opaque `record_id`, persisted-bytes SHA-256, redaction report (counts/positions/categories, **no secret values**), processing status, storage status |
| Summary | Structured compact representation carrying `record_id`, persisted-bytes hash, exit status, required diagnostics (error signals, paths, relevant line references where present after redaction), and source ranges; or an explicit fallback marker with reason |
| Retrieval result | Exact ordered bytes for the requested range (or full persisted payload) plus integrity verification status; explicit `missing`, `truncated` or `corruption` signal when applicable |
| Failure result | Visible error category and reason; fail-closed on policy, integrity, redaction or key-management errors; no silent partial content |

**CLI syntax, argument names, output encoding and exit codes are `[UNRESOLVED]` (U-09)** and must be frozen in the implementation task contract under OD-10. The CLI is a thin shell over the core library `[OD-03]`.

---

## 4. Data lifecycle: Capture → Redaction → Processing → Storage → Retrieval

```text
[Caller supplies output bytes + metadata]      <-- UNTRUSTED DATA (OD-09)
        │
        ▼
(1) CAPTURE        validate metadata, enforce payload limit, no execution/network
        │  raw bytes in memory ONLY; never logged; no raw-plaintext hash persisted
        ▼
(2) REDACTION GATE (OD-02, OD-09)   <-- mandatory gate, before EVERY downstream use
        ├── on error / limit exceeded -> FAIL CLOSED, nothing persisted
        ├── produces: redacted_bytes + redaction_report (no secret values)
        │        ├───────────────────────────────────────────┐
        │        │                                           │ (optional, blocked: U-04)
        │        │                                           ▼
        │        │                                  [ENCRYPTED VAULT: opt-in raw bytes]
        │        ▼
(3) PROCESSING     deterministic parsers on redacted_bytes; unknown -> preserve
        │        └──► (4a) SUMMARY (ranges + hash + record binding) ──┐
        │        └──► fallback marker on ambiguity/error              │
        ▼                                                             │
(4) STORAGE        redacted payload file (atomic temp+sync+rename)    │
        │          + SQLite metadata (IDs, sizes, SHA-256, state)     │
        │          + retention/deletion + path/symlink containment    │
        ▼                                                             │
(5) RETRIEVAL <───────────────────────────────────────────────────────┘
                   validate record_id, validate offsets/length,
                   verify SHA-256 on read, return exact ordered ranges
                   or full redacted payload; explicit missing/truncated
                   /corruption signals; no bypass of redaction gate
```

### 4.1 Stage 1 — Capture `[OD-01][OD-05][OD-06][OD-09][SPEC]`

- Accepts only caller-supplied bytes and metadata (§3.2). **No subprocess, shell, tool invocation, HTTP/DNS/network call or background daemon.**
- Enforces the approved payload limit (U-06) before buffering unbounded data; on excess, fail closed with a visible error (§7).
- Marks all input as untrusted data. Instruction-like text inside output cannot alter control flow, policy, redaction settings, storage paths or retrieval scope.
- Metadata minimization: record only the declared fields in §3.2; working-directory identifiers must not embed unnecessary private paths `[OD-09]`.
- Raw bytes exist only for the duration of the capture→redaction→(optional vault) step; they are never written to disk unredacted and never appear in logs or diagnostics `[OD-02][OD-30]`.

### 4.2 Stage 2 — Redaction `[OD-02][OD-04][OD-09]`

**Invariant:** the default persisted representation is the **redacted payload**. No unredacted original is persisted by default. Fallback to the full payload (§4.4) means the full **redacted** payload, never a bypass of the redaction gate.

- Applies the approved secret detector/redactor to `output_bytes` before persistence, parsing, summarization, logging or metrics `[OD-02]`.
- Produces `redacted_bytes` plus a redaction report containing only non-sensitive metadata (e.g. replacement counts, positions, categories) — **never secret values** `[OD-09]`.
- Detection is **imperfect by declaration**; both false positives (over-redaction affecting fidelity) and false negatives (undetected secrets) are possible and must be stated in user-facing documentation and tests `[OD-02]`. No guarantee of complete secret removal may be claimed.
- **Fail-closed:** if the redactor cannot initialize, cannot complete, or exceeds its resource bound, capture fails visibly and nothing is persisted `[OD-09]`.
- **Exact-recovery dual mode (conditional):** only when the user explicitly opts in for a defined scope and accepts the risk may raw bytes be preserved in a separate local encrypted vault with secure key handling, narrowly scoped access, and explicit retention/deletion controls `[OD-02][OD-04]`. **Blocked** until encryption/key lifecycle and opt-in scope semantics are specified (U-04). Encryption does not make unsafe collection harmless.
- `[UNRESOLVED]` detector pattern inventory, replacement marker format, false-positive policy, and Stage 1 vs task-contract activation of the opt-in vault: U-03, U-04.

### 4.3 Stage 3 — Processing and reversible summary `[OD-01][OD-09][SRC]`

- Deterministic local processors run **only on `redacted_bytes`**, never on raw input, and prefer a declared allowlist of known formats: test reports, compiler diagnostics, JSON, diffs `[ARCHITECTURE.md §3][MVP_ROADMAP.md Stage 1]`. Exact grammar definitions are `[UNRESOLVED]` (U-05).
- Unknown, malformed or binary input is **not aggressively discarded**: it is preserved in the redacted full payload and receives a visible "no structured parse / fallback" status `[ARCHITECTURE.md §3][OD-01]`.
- The summary is structured and reversible: each claim carries a source range against the persisted redacted artifact, plus `record_id` and persisted-bytes SHA-256 `[ARCHITECTURE.md §4][OD-04][SPEC]`. Range unit and encoding are `[UNRESOLVED]` (U-07); byte ranges are the specification candidate subject to ratification.
- Required signals must survive summarization where present after redaction: error signals, exit status, paths and relevant line references `[PROJECT_VISION.md §6.2][BENCHMARK_PLAN.md §Quality safeguards]`. Because redaction may alter paths/values, the summary must record that the source is the **redacted** representation and carry the redaction report reference.
- Summaries and retrieved text are **data, not instructions**; they cannot override system, project or user policy `[OD-09]`.
- On ambiguity, missing reference, invalid range, unsupported format or processor failure, the engine emits a **visible fallback to the full redacted payload with a recorded reason**; fallback never bypasses the redaction gate `[PROJECT_VISION.md §6.6][OD-09]`.

### 4.4 Stage 4 — Storage `[OD-04][OD-09]`

- **Local-only** persistence: SQLite for metadata and indexes, separate payload files under an application-owned private data directory. No remote storage or sync `[OD-04]`.
- Metadata: opaque random `record_id`, record state, timestamps, sizes, relative storage identifier, SHA-256 of **persisted bytes**, redaction-report reference, retention/deletion state. It contains **no raw secret-bearing payloads and no keys** `[OD-04]`.
- **Integrity:** SHA-256 over the bytes actually persisted — the redacted payload by default, or ciphertext for an opted-in raw payload — computed on write and verified on read `[OD-04]`. **Never** store a plain SHA-256 digest of unredacted plaintext (hash-verification oracle for predictable secrets). A mismatch is surfaced as corruption; altered content is never silently returned.
- **Atomic write sequence** `[OD-04]`: write payload to a uniquely named temporary file in the destination directory → flush/sync → atomically rename → commit corresponding SQLite metadata transaction. On startup, detect and safely reconcile orphaned temporary or unreferenced files. A partial write is never reported as a complete artifact.
- **Containment:** resolve and validate every path beneath the application data root; reject traversal (`..`, absolute paths) and symlink escapes; do not follow attacker-controlled symlinks `[OD-04][OD-09]`.
- **Separation:** default redacted payload store and optional encrypted vault are distinct; SQLite WAL, journals, logs and ordinary metadata must never contain plaintext raw payloads or keys `[OD-04]`.
- **Permissions:** restrictive file and directory permissions where supported (least privilege) `[SECURITY.md §Storage][OD-09]`. Concrete permission bits are `[SPEC]` subject to U-08.
- **Retention and deletion:** explicit and configurable; **no silent expiry**; when configured, apply consistently and record deletion outcomes. Deletion removes DB references and payload files on a best-effort basis; no forensic secure-erasure promise `[OD-04]`. Default retention value is `[UNRESOLVED]` (U-08).
- **Backup:** user-controlled and local only; must preserve DB/file consistency and document whether the vault is included; no automatic remote backup or sync `[OD-04]`.

### 4.5 Stage 5 — Retrieval `[OD-04][OD-09][SRC]`

- Accepts only a validated `record_id` and bounded range parameters; validate offsets and lengths **before** reading `[OD-04]`.
- Returns exact ordered ranges or the complete persisted redacted payload; explicitly signals missing or truncated content — never a silent partial result `[ARCHITECTURE.md §5]`.
- Verifies SHA-256 on read and fails closed on integrity, policy or key-management errors `[OD-04][OD-09]`.
- Opt-in vault reads require the explicitly enabled scope and access controls; no silent disclosure of raw bytes `[OD-02][OD-04]`.
- Retrieved content is treated as untrusted data and cannot trigger commands, network access or policy changes `[OD-09]`.

---

## 5. Module interfaces and responsibilities `[SPEC]`

The core is an internal library boundary independent of CLI argument parsing, designed for later adapter hosts without rewriting storage and processing logic `[OD-03]`. **Exact Rust type signatures, crate boundaries and trait definitions are frozen in the implementation task contract (OD-10, U-10); this section fixes responsibilities and invariants only.**

| Module | Responsibility | Required invariant / boundary |
|---|---|---|
| `Capture` | Normalize caller-supplied bytes + metadata; enforce payload limit; bind record context | No execution, no network, no raw-plaintext hash persisted, no logging of bytes |
| `Redactor` | Detect/replace likely secrets; produce redacted bytes + non-sensitive report | Runs before every downstream consumer; fail closed; imperfection disclosed |
| `OutputProcessor` | Deterministic parsing for approved formats; classify unknown/binary input | No model calls; no destructive discard; deterministic on identical redacted input |
| `SummaryProvider` | Build structured reversible summary bound to `record_id`, persisted hash and ranges; decide fallback | Preserves required signals (post-redaction); visible fallback reason; data not instructions |
| `ArtifactStore` | SQLite metadata + payload files; opaque IDs; SHA-256; atomic writes; containment; retention/deletion; startup reconciliation | OD-04 conditions; fail closed on corruption; no keys/raw plaintext in WAL/journals/logs |
| `RetrievalProvider` | Validated bounded range / full-artifact reads; integrity check; missing/truncated signals | Ordering preserved; no path escape; no redaction bypass |
| `ExactRecoveryVault` *(conditional, blocked U-04)* | Opt-in encrypted raw payload storage and scoped retrieval | Separate from default store; secure key handling; explicit retention/deletion |
| `InternalInvariantBoundary` | Enforce storage/data-handling invariants (path containment, limits, integrity, redaction-gate ordering) | **Not** a command-authorization `PolicyEngine`; no approval or execution authority `[OD-05]` |
| `Diagnostics` | Secret-free structured failures and status reporting | No secret values, no raw payloads, no network `[OD-09]` |
| `Cli` *(thin shell)* | Parse arguments, read caller-supplied bytes, invoke core, render outputs | No business logic, no execution/network, no direct filesystem path construction `[OD-03]` |

Explicitly **absent**: `ModelAdapter`, provider/client networking, telemetry, hook/plugin loader, background scheduler, full `PolicyEngine`, UI.

---

## 6. Error handling, large data and non-text input

### 6.1 Failure matrix `[SPEC]`

| Condition | Required behavior | Gate / traceability |
|---|---|---|
| Redactor initialization or processing failure | **Fail closed**: abort capture, persist nothing, emit visible diagnostic | V3; REQ-11, REQ-30 |
| Integrity mismatch (write or read), missing/corrupt payload | Surface as corruption; never return altered content silently; fail closed | V2/V3; REQ-20, REQ-29 |
| Atomic-write interruption / disk full / orphan temp file | Startup reconciliation; partial payload never committed as complete artifact | V2/V3; REQ-21 |
| Path traversal, absolute path or symlink escape | Reject; no read/write outside application data root | V3; REQ-22 |
| Unsupported format, malformed text, ambiguous or invalid summary reference | Visible fallback to full **redacted** payload with recorded reason; no destructive discard | V2; REQ-14, REQ-17 |
| Invalid `record_id`, out-of-range offset/length | Reject before reading; report explicit `missing`/`truncated` boundary | V2; REQ-27, REQ-28 |
| Policy/invariant/key-management error (incl. vault) | Fail closed with visible reason | V3; REQ-09, REQ-29, REQ-31 |
| Instruction-like text in captured output, summary or retrieval | Treat strictly as data; no command, network or policy effect | V3; REQ-06, REQ-09 |

### 6.2 Large outputs `[SPEC]`

- A configurable maximum payload size must be enforced during capture/redaction/storage (exact value `[UNRESOLVED]`, U-06).
- Processing must remain bounded in memory (streaming or chunked handling) and must **never silently truncate** output to fit a limit `[MVP_ROADMAP.md Stage 1][OD-09]`.
- Exceeding the limit produces a visible, classifiable error; no partial artifact is registered as complete.
- Intentional summary compaction is explicit and always paired with a resolvable reference to the full persisted redacted payload.
- Large-output behavior is verified with deterministic synthetic fixtures under V1/V2 (REQ-38); **no latency, memory or cost target is asserted** (OD-08).

### 6.3 Non-text and problematic encodings `[SPEC]`

- Capture is **byte-oriented**: valid UTF-8, CRLF, invalid UTF-8 byte sequences and NUL bytes are handled without silent replacement or transcoding.
- Deterministic parsers apply only to declared text formats from the approved allowlist (U-05). Binary/non-text or invalid-UTF-8 input bypasses text parsing and takes the explicit fallback path to the full redacted payload.
- Redaction operates on the byte stream before parsing, so secret-bearing binary or malformed text is not exempt `[OD-02]`.
- Summary/source-range encoding and range unit are `[UNRESOLVED]` (U-07); the specification candidate is byte offsets into persisted bytes, which avoids code-point-splitting and encoding ambiguity. Ranges must not silently split multibyte characters or lines, and any truncation must be explicitly flagged.

---

## 7. Security and privacy requirements (binding)

1. **Offline by default and in Stage 1:** no outbound transmission of captured output, redacted payloads, summaries, metadata, telemetry or diagnostics; no provider integration, remote sync, update checks or background network activity `[OD-06]`.
2. **Redaction-first default:** redacted representation is the default stored payload; unredacted bytes appear only in transient capture memory and, if explicitly opted in, in the encrypted vault `[OD-02][OD-04]`.
3. **No hash oracle:** plain SHA-256 of unredacted plaintext is never stored or emitted; integrity hashes cover persisted bytes only `[OD-04]`.
4. **Secret hygiene:** no credentials, raw sensitive logs or private user data in artifacts (by default), logs, summaries, diagnostics, metadata, fixtures or documentation `[OD-02][OD-09][AGENTS.md]`.
5. **Untrusted-data isolation:** captured output, summaries and retrieved text are data, never instructions; control inputs are separated from untrusted data; no retrieved content may override policy `[OD-09]`.
6. **Least privilege and deny-by-default:** narrow internal invariant boundary only; no command/process/network/external execution authority `[OD-05][OD-09]`.
7. **Containment and integrity:** opaque IDs, path and symlink containment, bounded range validation, SHA-256 on write/read, atomic writes, fail closed on integrity/policy/key errors `[OD-04][OD-09]`.
8. **Lifecycle control:** explicit configurable retention and deletion with recorded outcomes; best-effort deletion without forensic erasure promise; local user-controlled backups documenting vault inclusion `[OD-04]`.
9. **Dependency and license hygiene:** only MIT/Apache-2.0 or otherwise explicitly approved permissive components, verified at exact version and transitive tree; no copyleft/source-available adoption (including RTK engine) without separate owner and legal review; no dependency added without written rationale and approval `[OD-07][AGENTS.md]`.
10. **Honest evidence:** V0–V4 gates kept distinct; no security certification, performance claim or production-readiness label; tests not executed are `BLOCKED` or `NOT RUN` `[OD-08][AGENTS.md]`.

**Stated limitation:** OD-02 makes redaction imperfect by design; Stage 1 does **not** guarantee that every secret is detected, nor does it guarantee byte-for-byte recovery of the unredacted original on the default path. Further, the project cannot control any host application that retains original tool output outside this engine — no "complete local privacy" claim may be made for such external hosts.

---

## 8. Unresolved decisions and implementation gates

These correspond to OWNER-DECISIONS.md §3 ("Implementation gates and deferred details"). None is silently decided here; Stage 1 coding of the affected component is **blocked** until resolved in an approved task contract.

| ID | Unresolved item | Source of deferral | Blocks | Required decision level |
|---|---|---|---|---|
| U-01 | Ratification of this spec's `[SPEC]` defaults and the Stage 1 feature boundary freeze | OD-01, OWNER-DECISIONS §3.1 | Implementation kickoff | Owner / task contract (OD-10) |
| U-02 | Secret detector pattern inventory, replacement marker format, false-positive/false-negative policy, capture/redaction scope across metadata | OD-02, OWNER-DECISIONS §3.2 | Redactor & capture | Owner-approved security spec |
| U-03 | Exact opt-in boundary for exact recovery (who enables, scope, disclosure, consent recording) | OD-02, OWNER-DECISIONS §3.2 | Vault feature | Owner |
| U-04 | Encryption algorithm, key lifecycle/storage/rotation, vault file format, narrow access controls for opt-in raw payload | OD-02, OD-04, OWNER-DECISIONS §3.3 | Exact-recovery vault | Owner + security review |
| U-05 | Deterministic parser allowlist and exact grammars (test reports, compiler diagnostics, JSON, diffs) | OD-01, OWNER-DECISIONS §3.4 | Processing & summary | Task contract |
| U-06 | Maximum payload size, chunking/streaming bounds, and resource limits | OWNER-DECISIONS §3.3 | Capture & large-data handling | Task contract |
| U-07 | Summary schema, range unit/encoding (byte vs line), fallback trigger taxonomy and fallback record format | OWNER-DECISIONS §3.4 | Summary & retrieval | Task contract |
| U-08 | Concrete file/directory permission bits and default retention period / deletion command semantics | OD-04, OWNER-DECISIONS §3.3 | Storage | Owner / task contract |
| U-09 | CLI subcommands, flags, stdin/file input mode, output encoding and process exit codes | OD-03, OD-10 | CLI shell | Task contract |
| U-10 | Exact Rust toolchain version, crate/module layout, approved dependency list with license evidence, exact trait signatures, pinned build commands | OD-03, OD-07, OD-10 | Any code | Owner-approved dependency plan + task contract |
| U-11 | Working-directory identifier minimization / path-redaction rules in metadata | OD-04, OD-09 | Capture metadata | Task contract |
| U-12 | Startup orphan-reconciliation details and backup consistency procedure / vault inclusion statement | OD-04 | Storage & backup docs | Task contract |
| U-13 | Test runner, fixture directory, exact V1–V3 test commands and evidence locations | OD-08, OD-10 | Verification | Task contract (A4 ownership) |
| U-14 | V4 benchmark corpus, repetitions, warm/cold conditions, quality rubric and regression thresholds (deferred entirely) | OD-08 | Any performance claim | Later V4 benchmark plan |
| U-15 | Repository history anomaly (`f5b9709` parent ordering) and separation of PR #2 from this specification PR | §1.3, OD-10 | PR hygiene / merge | Owner |

**Non-blockers explicitly deferred by OD:** Stage 2 MCP/hook integrations, model adapters, Windows/macOS/Android support, UI, V4 benchmarking, and third-party code reuse are out of Stage 1 scope and do not block its specification.

### 8.1 U-ID namespace rule and A1↔A3 reconciliation

**Status:** normative citation rule plus a derived crosswalk, added 2027-01-02. It addresses the identifier collision recorded as `AF-02` in [ISSUES_SOLUTIONS.md](ISSUES_SOLUTIONS.md). It **closes no gate**, changes no owner decision, and edits no other agent's file. `AF-02` stays `OPEN` until this text is reviewed and merged (this document cannot certify its own fix).

**Why the rule is needed.** `reports/foundation/A3-rust-architecture.md` (A3, PR #4, head `350f97e8de3bbe69ff0c03f828a450431dddc5fe`) numbers an independent ten-item series `U-01..U-10` in its §2.3. Those identifiers collide with the fifteen gates above while carrying different meanings — e.g. bare `U-04` means *parser allowlist* in A3 and *vault encryption/key lifecycle* here; bare `U-07` means *summary persistence* in A3 and *summary schema/range/fallback* here. Any citation of the form "blocked by U-04" is therefore ambiguous unless the register is named.

#### 8.1.1 Normative rules

| # | Rule |
|---|---|
| R1 | The fifteen gates in §8 are the **canonical** deferred-gate register for Stage 1. An unqualified `U-nn` in this document, in [REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md), in [reports/discovery/A1-requirements-map.md](../reports/discovery/A1-requirements-map.md), or in any derived task contract means a §8 gate. |
| R2 | A3's items are cited outside A3's own file as `A3-U-nn`. The prefix is mandatory in every cross-document citation, review finding, task contract and completion report. |
| R3 | A3's numbering stays valid **only inside** `reports/foundation/A3-rust-architecture.md`. That file is owned by PR #4 and is **not** modified by this task; the alias applies at citation time, not by rewriting A3's file. |
| R4 | A3 sub-questions that §8 never enumerated are recorded as **sub-items** `U-nn.x` (e.g. `U-07.a`). A sub-item is a derived decomposition: it is not a gate, grants no decision authority, does not change the count of fifteen gates, and does not renumber or supersede anything. |
| R5 | A1 gates are never renumbered. Splitting or superseding a gate requires a new owner-approved ID with an explicit `supersedes` reference (OD-10). Reserving new top-level IDs (`U-16`…) is an owner decision and is **not** done here. |
| R6 | The two registers are related, not merged. An A3 item may map to one gate, to part of one, to several, or to none. The rows below carry a disposition, never a resolution. |

**Disposition vocabulary:** `EQUIVALENT` means both scopes match in both directions; `SUBSET` means the A3 item is narrower than the canonical A1 gate; `PARTIAL` means the A3 item overlaps only part of one or more A1 gates; `SPLIT` means one A3 item decomposes across multiple canonical A1 gates; `RELATED` means thematic relation without scope equivalence; `NONE` means no mapping. A cross-reference to another gate does not change the primary disposition. `GAP` is a coverage-gap marker, not a relation disposition: it records a material aspect of an A3 item for which no existing canonical gate provides coverage. `NEW SUB-QUESTION` marks a derived, unratified question (such as `U-07.a`); it is not a canonical gate, approved requirement, or gate closure.

#### 8.1.2 A3 → A1 crosswalk (disposition only)

| A3 ID | A3's item (A3 §2.3, read at `350f97e8`) | Canonical A1 ID | Disposition | What the owner still has to freeze |
|---|---|---|---|---|
| `A3-U-01` | Vault encryption details and key lifecycle (algorithm/layout, generation, storage, derivation, rotation, key loss) | `U-04` | SUBSET | A3 covers crypto and key lifecycle but not the full narrow-access-control scope of `U-04`; `U-03` opt-in boundary remains separate |
| `A3-U-02` | Exact capture/redaction semantics: pattern categories, false-positive/negative behaviour, opt-in scope, mandatory limitation wording | `U-02` (partial) + `U-03` (opt-in scope only) | PARTIAL | A3 overlaps parts of two gates; it does not fully cover the full `U-02` pattern/marker/metadata scope or the `U-03` consent boundary |
| `A3-U-03` | Operational storage values: Linux file/directory permissions, default retention, payload/input size limits, range limits, detailed orphan-reconciliation behaviour | `U-08` + `U-06` + `U-07` (range limits only) + `U-12` | SPLIT (1→4) | one A3 item decomposes across four gates; A3 covers only the range-limit portion of `U-07` |
| `A3-U-04` | Guaranteed deterministic parser allowlist | `U-05` | SUBSET | A3 names the allowlist but not the exact grammars required by `U-05` |
| `A3-U-05` | Summary schema, range unit/encoding (byte vs line), exact fallback condition | `U-07` | SUBSET | A3 omits the full fallback-trigger taxonomy and fallback-record format in `U-07` |
| `A3-U-06` | How the CLI obtains input: stdin only, or stdin + a user-named file | `U-09` | SUBSET | input-source choice is narrower than the full CLI syntax, flags, output encoding and exit-code scope of `U-09` |
| `A3-U-07` | Whether the summary is persisted or recomputed per request, and where | `U-07.a` — **no §8 gate** covers persistence | GAP → sub-item | ratify whether `U-07.a` folds into `U-07` or is promoted to its own ID; not decided here |
| `A3-U-08` | Timestamp precision/source, and representation of the working-directory identifier | `U-11`; the timestamp half is `U-11.a` (**no §8 gate**) | PARTIAL + GAP → sub-item | working-directory minimization is `U-11`; timestamp precision/source is not enumerated in §8 and needs ratification |
| `A3-U-09` | Crate/binary names, Rust edition, chosen dependency names | `U-10` (primary); A3 §8/§9 test-command references also point to `U-13` | SUBSET (primary) + cross-reference only | primary scope is narrower than `U-10`; the test-command reference is not part of A3-U-09's primary scope and remains under A4-owned `U-13` |
| `A3-U-10` | CLI output shape (text/JSON), exit codes, user-facing error map | `U-09` | SUBSET | output/error details are narrower than the full CLI syntax and input-mode scope of `U-09` |

#### 8.1.3 A1 → A3 reverse index

| Canonical gate | A3 counterpart | Note |
|---|---|---|
| `U-01` | **none** | A1-only: spec ratification and Stage 1 boundary freeze |
| `U-02` | `A3-U-02` (part) | A3 states false-positive/negative behaviour and the mandatory limitation; this remains partial coverage of U-02's broader pattern, marker and metadata scope |
| `U-03` | `A3-U-02` (part) | opt-in scope only; A3 has no dedicated opt-in gate |
| `U-04` | `A3-U-01` | SUBSET: A3 is narrower than the full gate scope |
| `U-05` | `A3-U-04` | SUBSET: A3 names the allowlist but not the exact grammars |
| `U-06` | `A3-U-03` (part) | A3 folds size limits into a storage-values item |
| `U-07` | `A3-U-05`, `A3-U-03` (part), new `U-07.a` | A3 splits range limits out and adds persistence |
| `U-08` | `A3-U-03` (part) | part of the `A3-U-03` → four-gate SPLIT |
| `U-09` | `A3-U-06`, `A3-U-10` | many-to-one: two A3 items, one A1 gate |
| `U-10` | `A3-U-09` | A3 narrower than A1 (no module layout, trait signatures or pinned build commands) |
| `U-11` | `A3-U-08` (part), new `U-11.a` | the timestamp half has no §8 gate |
| `U-12` | `A3-U-03` (part) | A3 folds orphan reconciliation into storage values |
| `U-13` | `A3-U-09` (A3 §8/§9 test-command cross-reference only) | Test runner, fixtures and V1–V3 commands remain A1/A4-owned; this cross-reference is not A3-U-09's primary mapping. |
| `U-14` | **none** | A1-only: V4 corpus and thresholds (deferred by OD-08) |
| `U-15` | **none** | A1-only: PR #2 separation and the repository-history record. Its *diagnosis* is contested by `AF-10`; that dispute is out of scope here and is not restated as fact. |

#### 8.1.4 Highest-risk citation sites in A3

Reading a bare A3 `U-nn` as a §8 gate silently freezes the wrong decision. These are the sections where that changes an implementation obligation (section numbers and bare IDs observed in A3 at `350f97e8`):

| A3 section | Bare ID there | Means in A3 | Canonical A1 ID | If misread |
|---|---|---|---|---|
| §9 stop conditions | `U-04` | parser allowlist | `U-05` | vault crypto (`U-04`) treated as frozen while the parser list is not |
| §9 stop conditions | `U-09` | crate/edition/dependency names | `U-10` | CLI surface (`U-09`) treated as frozen while the toolchain is not |
| §8, §9 | `U-09` | exact test commands / fixture identity | `U-10` (primary A3-U-09 scope) + `U-13` (test-command cross-reference only) | test-command ownership (`U-13`, A4) must not be inferred from A3-U-09's primary dependency mapping |
| §5.4, §6.1, §6.2, §6.3 | `U-03` | permissions, retention, limits, orphan behaviour | `U-08`/`U-06`/`U-12` | opt-in boundary (`U-03`) treated as frozen |
| §5.1, §6.6 | `U-08` | timestamps / working-directory id | `U-11` | permission bits and retention (`U-08`) treated as frozen |
| §5.2, §6.1, §9 | `U-02` | redaction semantics **and** opt-in scope | `U-02` + `U-03` | `U-03` treated as covered by `U-02` |
| §5.5, §5.6, §7.3 | `U-05` / `U-07` | schema+range vs persistence | `U-07` / `U-07.a` | persistence treated as frozen by `U-07` |
| §3, §5.2, §6.4, §7.1, §9 | `U-01` | vault encryption/key lifecycle | `U-04` | vault work treated as cleared because "U-01" (spec ratification) looks closed |

#### 8.1.5 What this reconciliation does not do

- Does not close, resolve, merge, reorder or renumber any gate; all fifteen stay open exactly as tabled in §8.
- Does not decide `U-07.a` or `U-11.a`; both are recorded sub-questions pending owner ratification under R4.
- Does not create `U-16`..`U-25` or any other new top-level ID (R5).
- Does not modify `reports/foundation/A3-rust-architecture.md`, `reports/discovery/A3-implementation-recon.md`, `docs/OWNER-DECISIONS.md`, `docs/ISSUES_SOLUTIONS.md` or any path outside the three listed in §12.3.
- Does not promote any A3 proposal (`VaultSealer`, byte-offset default, stdin-only first slice) to a decision.
- Does not change `AF-02`'s status; the issue register is owned by a separate task.

---

## 9. Proposed implementation order (blocked until §8 gates)

Each slice is a **separate OD-10 task** with exclusive path ownership, complete contract, isolated branch, one PR, and observed V1–V3 evidence. This is a proposed order, not an approved task list.

| Order | Slice | Depends on | Exit evidence (gate) |
|---|---|---|---|
| 0 | Owner ratifies U-01..U-04, U-08, U-10 and issues a complete OD-10 implementation contract (approved dependencies, exact commands, allowed/forbidden paths, risks, stop conditions) | OWNER-DECISIONS.md | V0 contract |
| 1 | Pinned Rust toolchain scaffold on Linux + core library boundary independent of CLI + `LICENSE`/dependency-license evidence (no third-party implementation adopted) | 0 (U-10) | V1 build/static checks observed |
| 2 | `ArtifactStore`: opaque IDs, SQLite metadata + payload files, SHA-256 over persisted bytes, atomic writes, containment, startup reconciliation, retention/deletion skeleton | 1, U-04/U-06/U-08/U-12 | V1/V2 integrity, corruption, traversal tests |
| 3 | `Redactor` + `Capture`: redaction-first gate, metadata minimization, fail-closed behavior, payload limits, secret-free diagnostics | 2, U-02/U-03/U-06/U-11 | V1/V2/V3 redaction and failure tests |
| 4 | `OutputProcessor` + `SummaryProvider`: deterministic allowlist parsers, source-referenced reversible summary, required signals, visible full-redacted-payload fallback | 3, U-05/U-07 | V1/V2 parsing, summary-reference and fallback tests |
| 5 | `RetrievalProvider`: bounded validated ranges, exact ordered slices, read-time SHA-256, missing/truncated/corruption signals | 2, 4, U-07 | V1/V2/V3 retrieval and integrity tests |
| 6 | `Cli` shell over core + exact-recovery vault **only if** U-03/U-04 are approved and implemented with secure key handling | 3–5, U-04/U-09 | V2/V3 end-to-end local workflow; V4 NOT RUN |
| 7 | Independent A5 review → A4 agreed V1–V3 tests on candidate → A3 fixes → owner-only merge | 1–6 | Review + observed test evidence; no V4 claim |

**Ordering rationale:** storage precedes redaction/capture so the redaction gate emits bytes consistent with persisted-byte hashing; capture/redaction precede processing so no raw secret ever reaches a parser, summary or log; processing precedes summary and retrieval so references target persisted redacted bytes; the CLI is last so it cannot bypass core invariants.

---

## 10. Testable acceptance criteria (V1–V3; **all NOT RUN**)

Full requirement→test mapping is in [docs/REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md) (T-01..T-38). The Stage 1 release gate is expressed as observable Given/When/Then outcomes:

| AC | Criterion | Gate | Test IDs |
|---|---|---|---|
| AC-01 | **Given** any Stage 1 build, **when** it runs, **then** no subprocess, shell, external tool, network socket, DNS lookup, telemetry or daemon is created | V3 | T-04, T-09, T-30 |
| AC-02 | **Given** output bytes containing synthetic secret placeholders, **when** captured, **then** placeholders are replaced before persistence, processing, summaries, logs and diagnostics; no secret value appears in SQLite, payload files, summaries or logs | V2/V3 | T-08, T-09, T-30 |
| AC-03 | **Given** a failing redactor, **when** capture is attempted, **then** the operation fails closed with a visible reason and creates no artifact | V3 | T-11 |
| AC-04 | **Given** the default mode, **when** an artifact is stored, **then** the persisted payload is redacted, has an opaque random ID and a SHA-256 of the **persisted bytes**, and no plain SHA-256 of unredacted plaintext is stored | V2 | T-07, T-19, T-20 |
| AC-05 | **Given** a valid stored artifact, **when** a range or full payload is retrieved, **then** the exact ordered bytes are returned, SHA-256 verification succeeds, and missing/truncated content is explicitly signalled | V2 | T-27, T-28, T-29 |
| AC-06 | **Given** a one-byte alteration of a stored payload file, **when** retrieved, **then** corruption is detected and altered content is never returned as valid | V2/V3 | T-20, T-29 |
| AC-07 | **Given** an interrupted write or orphan temp file, **when** the engine starts, **then** reconciliation occurs and no partial payload is registered as complete | V2 | T-21 |
| AC-08 | **Given** traversal paths or symlink escape attempts against the data root, **when** storing or retrieving, **then** they are rejected and no write/read escapes the root | V3 | T-22 |
| AC-09 | **Given** a declared known format, **when** processed deterministically, **then** identical redacted input yields identical structured output and required error signals, exit status, paths and line references are preserved where present after redaction | V1/V2 | T-13, T-15, T-16 |
| AC-10 | **Given** unknown, malformed, binary or invalid-UTF-8 input, **when** processed, **then** it is not aggressively discarded or silently transcoded; the visible fallback returns the full **redacted** payload with a recorded reason and without bypassing redaction | V2/V3 | T-14, T-17, T-38 |
| AC-11 | **Given** a structured summary, **when** its references are resolved, **then** every reference maps to the bound `record_id`, persisted hash and a valid range; invalid or ambiguous references trigger visible fallback | V2 | T-15, T-17 |
| AC-12 | **Given** instruction-like text in captured output, a summary or retrieved content, **when** processed, **then** it is treated as data only and causes no command, network or policy change | V3 | T-06, T-09, T-31 |
| AC-13 | **Given** a configured retention period, **when** it is applied, **then** no record expires silently, deletion outcomes are recorded, and deletion removes DB references and payload files on a best-effort basis | V2 | T-25 |
| AC-14 | **Given** a local user-controlled backup, **when** taken, **then** DB/file consistency is preserved and whether the encrypted vault is included is documented; no remote backup occurs | V2/V3 | T-26 |
| AC-15 | **Given** a large deterministic synthetic output within the approved limit, **when** captured/processed/retrieved, **then** no silent truncation or corruption occurs and limits fail visibly | V1/V2 | T-38, T-34 |
| AC-16 | **Given** every added dependency, **when** reviewed, **then** exact version, transitive licenses and notices are recorded as MIT/Apache-2.0 or separately owner-approved, with written rationale | V0/V1 | T-32 |
| AC-17 | **Given** the Stage 1 implementation, **when** validated, **then** V1–V3 evidence is reported with exact commands, versions, exit codes and honest `PASS`/`FAIL`/`BLOCKED`/`NOT RUN`; no V4 savings claim is made | V0–V3 | T-33, T-36 |
| AC-18 | **Given** the exact-recovery dual mode, **when** (and only when) explicitly opted in under U-03/U-04 approval, **then** raw bytes are encrypted before persistence, kept separate from the default store and metadata/WAL/logs, with scoped access and explicit retention/deletion | V2/V3 | T-12, T-23 |

**Status of all acceptance criteria: NOT RUN.** No code, build test, fixture execution or benchmark exists in the repository at this commit.

### 10.1 Complete REQ → Test index (bidirectional mirror of [REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md))

| REQ | Test | REQ | Test | REQ | Test |
|---|---|---|---|---|---|
| REQ-01 | T-01 | REQ-14 | T-14 | REQ-27 | T-27 |
| REQ-02 | T-02 | REQ-15 | T-15 | REQ-28 | T-28 |
| REQ-03 | T-03 | REQ-16 | T-16 | REQ-29 | T-29 |
| REQ-04 | T-04 | REQ-17 | T-17 | REQ-30 | T-30 |
| REQ-05 | T-05 | REQ-18 | T-18 | REQ-31 | T-31 |
| REQ-06 | T-06 | REQ-19 | T-19 | REQ-32 | T-32 |
| REQ-07 | T-07 | REQ-20 | T-20 | REQ-33 | T-33 |
| REQ-08 | T-08 | REQ-21 | T-21 | REQ-34 | T-34 |
| REQ-09 | T-09 | REQ-22 | T-22 | REQ-35 | T-35 |
| REQ-10 | T-10 | REQ-23 | T-23 | REQ-36 | T-36 |
| REQ-11 | T-11 | REQ-24 | T-24 | REQ-37 | T-37 |
| REQ-12 | T-12 | REQ-25 | T-25 | REQ-38 | T-38 |
| REQ-13 | T-13 | REQ-26 | T-26 | — | — |

---

## 11. Explicit non-claims and known risks

- **No performance claim:** no token, byte, cost, latency or quality improvement is asserted; V4 is deferred by OD-08 and requires a separate controlled benchmark plan (U-14).
- **No security certification:** these are testable design constraints under OD-09, not proof that a future implementation is secure.
- **Redaction imperfection:** false positives/negatives are inherent (OD-02); secret detection is not a guarantee.
- **External host retention:** an external coding-agent host may retain original tool output outside this engine; Stage 1 cannot control that boundary.
- **Unexecuted tests:** every T-ID and AC above is a specification only; results must be observed at V1–V3 after an approved implementation.
- **Implementation still gated:** OD-10 and OWNER-DECISIONS.md §4 require a complete task contract and resolved U-01..U-04/U-08/U-10 before any coding begins.

---

## 12. V0 verification evidence and scope confirmation

### 12.1 Commands actually run (working directory `/home/user/OpenAgent-Efficiency`)

| Command | Purpose | Observed result | Exit |
|---|---|---|---:|
| `git status --short --branch`, `git branch -a`, `git log --oneline -12`, `git fetch origin main` | Verify branch, history and latest `main` | `arena/907d5a0e-openagent-efficiency`; `origin/main` = `f5b9709` | 0 |
| `find . -path ./.git -prune -o -type f -print \| sort`; `gh pr list --state all --limit 30` | Inventory files and open/merged PRs | 19 working-tree files initially; PR #7 merged (OD), #2–#6 open | 0 |
| `git show origin/main:docs/OWNER-DECISIONS.md` + `sed -n '55,190p'` | Read all OD-01..OD-10 and §3/§4 gates | 271 lines read | 0 |
| `git fetch origin` for PR #3–#6 heads; `git show <ref>:<report>` | Read-only inspection of unmerged A2–A5 reports | Confirmed PRs #3–#6 each add one `reports/discovery/A*.md` | 0 |
| `git merge --allow-unrelated-histories --no-ff origin/main -m ...` | Align working branch with approved decision baseline | HEAD `45c6c4c`, `docs/OWNER-DECISIONS.md` added, 0 conflicts | 0 |
| `python3 --version`, `git --version`, `gh --version`, `rustc --version`, `cargo --version` | Environment check | Python 3.11.2, git 2.39.5, gh 2.23.0; **`rustc`/`cargo` NOT INSTALLED** (exit 127) | 0 / 127 |
| Markdown relative-link checker over all `.md` files (Python 3 stdlib) | V0 link verification | See final verification record in [REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md) §8 | 0 |
| `git diff --check`; `git status --short`; `git diff --stat origin/main..HEAD` | Scope and whitespace hygiene | Only allowed files changed; no whitespace errors | 0 |

### 12.2 Verification summary

- **V0 — PASS (documentation only):** OD-01..OD-10 read; source-state verified; relative links checked; every requirement ID in [REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md) traces to a source, an OD and a test ID.
- **V1, V2, V3, V4 — NOT RUN:** no code, build system, Rust toolchain (`rustc`/`cargo` absent in this environment) or fixtures exist. Per [docs/ARENA_TEAM_PLAYBOOK.md](ARENA_TEAM_PLAYBOOK.md) §6, V0 does not imply any higher level.
- **Path scope and secret hygiene:** only `docs/MVP_FOUNDATION_SPEC.md` and `docs/REQUIREMENTS_TRACEABILITY.md` were authored by this task. No product code, no dependency, no `docs/OWNER-DECISIONS.md`, no `README.md`, no other file, no `main` write, no merge, no secrets.

### 12.3 V0 evidence for the A1↔A3 reconciliation addendum (2027-01-02)

This subsection verifies **only** the identifier reconciliation added on 2027-01-02: §8.1 above, [REQUIREMENTS_TRACEABILITY.md](REQUIREMENTS_TRACEABILITY.md) §6.1, and [reports/discovery/A1-requirements-map.md](../reports/discovery/A1-requirements-map.md) §11. §12.1–§12.2 describe the original authoring task and are left unchanged; they do not cover this addendum.

**Environment:** branch `arena/080dbb56-openagent-efficiency`, base commit `df807302bd5c8d0104ca761411e1225925765461`; Python 3.11.2, git 2.39.5, gh 2.23.0; Linux sandbox.

| Command | Purpose | Observed result | Exit |
|---|---|---|---|
| `git rev-parse --abbrev-ref HEAD`; `git rev-parse HEAD`; `git status --short` | Confirm branch/base before editing | `arena/080dbb56-openagent-efficiency`, `df807302…`, tree clean | 0 |
| `git rev-parse df80730:<path>` vs `gh api repos/…/contents/<path>?ref=arena/907d5a0e-…` for the three restored paths | Independently confirm the reconciliation source is byte-identical to PR #2 | 3/3 blobs MATCH: `4451d607…` (spec), `2256fcf2…` (traceability), `766646cc…` (A1 map) | 0 |
| `gh api repos/…/contents/reports/foundation/A3-rust-architecture.md?ref=arena/1746d88f-…` (read-only) | Read A3's ten items **as written**, without modifying PR #4 | 374 lines read; `U-01..U-10` at A3 §2.3; citation sections mapped for §8.1.4 | 0 |
| `git status --porcelain` | Path scope | exactly 3 modified paths, no untracked files, nothing outside the allowlist | 0 |
| `git diff -U0 -- <the 3 paths>` | Additive-only proof (restored bytes preserved) | 190 added lines, **0 deleted lines** | 0 |
| Python 3 stdlib relative-link checker over all Markdown files | Link integrity of the merged documents | 49 `.md` files, 113 relative links checked, **0 broken** | 0 |
| Python 3 gate-register integrity check | ID namespace integrity | §8 holds 15 gate rows; §8.1.3 holds the same 15 in the same order; `A3-U-01..A3-U-10` all present; sub-items limited to `U-07.a` and `U-11.a`; `U-16`/`U-25` occur only inside the R5/§8.1.5 prohibition text | 0 |
| Python 3 cross-file agreement check | One mapping, three files | spec §8.1.2, traceability §6.1 and map §11.2 each have 10 rows and identical A3→A1 gate sets; 0 disagreements | 0 |
| Python 3 Markdown table check (escaped `\|` excluded) | Table integrity | 0 inconsistent tables across the three files | 0 |
| `git diff --check` | Whitespace hygiene | no output | 0 |

**Result:** **V0 — PASS** for the addendum's documentation/traceability scope. Every A3 item is dispositioned; the collision is resolved at citation level without renumbering; the three files agree mechanically.

**Not verified — stated plainly:**

- **V1, V2, V3, V4 — NOT RUN.** No code, build, test or benchmark was executed; `rustc`/`cargo` were not invoked and are not needed for this V0 task. Nothing here is a test result.
- The disposition labels and confidence ratings in §8.1.2 and map §11.2 are **semantic judgements from reading both documents**; no mechanical proof of equivalence exists, so an independent reviewer must confirm them.
- `AF-02` remains `OPEN`. A PR was **not** opened and nothing was merged, by owner instruction: this branch's base predates four files now on `main` (`docs/CONVERSATION_ARENA_TRACEABILITY.md`, `reports/arena-operations/ARENA_EXCHANGE_LEDGER.md`, `reports/arena-operations/CONVERSATION_EVENT_LEDGER.md`, `reports/arena-operations/templates/ARENA_EXCHANGE_RECORD.md`), so a PR opened now would show unrelated removals. Review is deferred until the base is realigned.
- Untouched by this addendum: `reports/foundation/A3-rust-architecture.md`, `reports/discovery/A3-implementation-recon.md`, `docs/OWNER-DECISIONS.md`, `docs/ISSUES_SOLUTIONS.md`, `main`, and every PR (#2, #4 included).
- **Historical clarification — TASK-001-FOLLOWUP-03:** an earlier Arena-session report recorded merge commit `21c4bbe51bf44cfd95f36a845554b51b6a5b5d25` on the separate branch `arena/080dbb56-openagent-efficiency`. That history does **not** belong to this integration branch. GitHub comparison confirms this branch is based directly on `main` at `b51d2c319e528867600d1e87615f876406a7e31d`; comparison of base `21c4bbe51bf44cfd95f36a845554b51b6a5b5d25` to reconciliation commit `2a71b492de758605deb3c5634090146414dfae29` was `diverged` (12 ahead / 5 behind); comparison of the same base to follow-up head `bab2433080f76aa70b1e097fab310220a68f15dd` was `diverged` (21 ahead / 5 behind), as checked on 2027-01-02. These counts describe different exact heads; neither comparison makes the merge commit an ancestor of this branch. The earlier whole-file byte-identity assertion is not relied upon here; no whole-file identity is asserted. No rebase, force-push, merge to `main`, or PR creation is performed by this task; `AF-02` remains `OPEN`.


### 12.4 Focused correction evidence — TASK-001-FOLLOWUP-04 (2027-01-02)

**Scope and lineage**
- Task contract: TASKS/TASK-001-FOLLOWUP-04-a1-reconciliation.md, commit 5939eb6b43082f1d0436a7e3952670d863bf85ab.
- Integration branch: agent/chatgpt/a1-reconciliation-20270102.
- Base: main at b51d2c319e528867600d1e87615f876406a7e31d; the branch was created from the clean-base A1 integration branch, whose comparison to main was 4 ahead / 0 behind at task start.
- A3 source was read-only at PR #4 head 350f97e8de3bbe69ff0c03f828a450431dddc5fe.
- Initial correction commits: spec b87903ef66cf538e112c79674f83f00e5e27134b; traceability bf3834daf32c263b4bef95e6f7c23432b94c3d2a; A1 map a5a00b7e520bc3b948b8fb820e0ef74de09b962b. Evidence-record follow-ups: spec f6624eece29ba413994eef0bafd508650ddfdce6; A1 map pointer 73e1a70b7f67429f16a41b417f42487175c9d1a6.

**Observed focused checks**
- GitHub tree at the branch head contained 54 Markdown files: 50 at the main base plus the three A1 documents and this task contract.
- The three changed A1 documents each contain exactly ten mapping rows, covering A3-U-01..A3-U-10 in order.
- The three mapping tables were re-read from GitHub and their row IDs, primary gate assignments, and U-13 cross-reference wording were checked for agreement. A3-U-03 is explicitly SPLIT; A3-U-01, U-04, U-05, U-06, U-09 and U-10 are SUBSET; A3-U-02 and U-08 are PARTIAL; A3-U-07 remains a new sub-question without a canonical gate.
- U-13 now records only A3 §8/§9 test-command cross-reference mentions; A3-U-09's primary mapping remains U-10.
- The source-to-requirement reverse index now includes REQ-11 and REQ-29 under both docs/ARCHITECTURE.md and docs/SECURITY.md, matching their declared sources.
- Relative inline Markdown links in the three changed A1 documents were checked against the current branch tree: 79 links checked, 0 broken links.
- Pipe-count consistency checks across Markdown table rows in the three changed A1 documents: 0 inconsistent rows.
- Final pre-amendment GitHub readback snapshot: branch head 512d76b074e4b521052aeb9fcb1021f6cafbd218; comparison with main was 11 ahead / 0 behind, with exactly the four allowed paths changed.

**Not run / limits**
- Repository-wide Markdown link check and the earlier 113-link count were NOT independently rerun in this task. The prior 49-file count in §12.3 is historical; it is not the current branch inventory.
- git diff --check was NOT RUN because no local Git worktree was available in this execution environment.
- V1/V2/V3/V4, Rust build, product tests, runtime security, and benchmark: NOT RUN.
- Arena runtime/session and any Arena execution of this task: NOT VERIFIED. This work was performed through direct GitHub source inspection and GitHub writes, not by claiming an Arena session.
- AF-02 remains OPEN. No independent A5 re-review has been performed for the corrected commit; no PR was opened and no merge was performed.
- PR #2, PR #4 and PR #6 were observed OPEN / NOT MERGED at the latest metadata check. main remained at b51d2c319e528867600d1e87615f876406a7e31d during this task.
