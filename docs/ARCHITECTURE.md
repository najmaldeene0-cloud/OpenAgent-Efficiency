# Architecture (Proposed)

**Status:** Draft. This document describes boundaries to validate, not implemented components. The approved Stage 1 decisions in `docs/OWNER-DECISIONS.md` take precedence over this proposal.

## Stage 1 design overview

```text
Standalone Rust CLI (Linux first validated target)
                    |
              Capture boundary
                    |
          Secret detection / redaction
                    |
        Deterministic output processors
                    |
       Summary + traceable source references
                    |
        Local Artifact Store (SQLite + files)
          |                         |
  Redacted payload          Optional encrypted vault
  (default persisted)       (explicit scoped opt-in only)
          |
    Bounded retrieval
          |
  Local metrics / diagnostics
  (no telemetry or outbound traffic)
```

Later-phase adapters (not Stage 1 components): tool/host integrations, MCP, local or external model providers, provider routing, and additional platform hosts.

## Core modules

### 1. Capture

Accepts tool output and only the metadata required by the Stage 1 contract, such as exit status and safe artifact metadata. Avoid collecting secrets by default. Detection and redaction are imperfect; false positives and false negatives must be documented, observable, and tested. The capture path must not persist unredacted content as a fallback when redaction or classification fails.

### 2. Redaction

Detects likely secret-bearing spans and produces a redacted representation with stable, documented replacement markers. The implementation contract must define supported detectors, matching boundaries, overlap handling, marker format, hold-back behavior, and failure semantics. A successful redaction pass is not a guarantee that every secret was detected.

### 3. Artifact store

Stage 1 uses local SQLite metadata plus separate payload files, subject to OD-04. The redacted representation is the default persisted payload. Do not persist unredacted raw output in ordinary payload files, metadata, logs, SQLite WAL, or journals.

Exact-original preservation is a separate, explicit opt-in path for a defined scope in a local encrypted vault. It requires approved cryptographic design, secure key handling, narrow access, and explicit retention/deletion controls before implementation. Encryption does not make unnecessary collection safe, and secure deletion must not be guaranteed without evidence.

Integrity hashes apply to the bytes actually persisted: the redacted payload by default or ciphertext for an opted-in raw payload. Do not store a plain SHA-256 digest of unredacted plaintext.

### 4. Structured processors

Use deterministic parsers first for only the formats included in the approved Stage 1 parser contract (for example, selected test reports, compiler diagnostics, JSON, or diffs if explicitly included). Unknown text must not be aggressively discarded. Parser failures must preserve the safe stored representation and produce explicit diagnostics.

### 5. Summary

Produces compact summaries with references to ranges in the stored representation. Stage 1 summarization is deterministic; model-based summarization and model-provider calls are later-phase possibilities, not Stage 1 dependencies. A summary must distinguish observed facts from inferred explanations and preserve required error signals, exit status, paths, and relevant line references.

### 6. Retrieval

Fetches bounded ranges from the stored representation and preserves ordering, provenance, and truncation status. Retrieval returns the redacted representation by default. Access to an opted-in raw vault payload is separate, scoped, and subject to the vault authorization and lifecycle contract. If content is unavailable, corrupted, or outside the authorized scope, report that state; do not silently bypass redaction.

### 7. Local metrics and diagnostics

Records only the local measurements required for correctness and later evaluation, such as bytes, processing duration, parser outcomes, and locally available task metrics. Estimates must be labelled as estimates. Stage 1 has no telemetry, external reporting, provider calls, or outbound network activity.

### 8. Safety boundary

Stage 1 is an output-processing tool, not an autonomous execution agent. It does not expose shell, process, arbitrary command, network, or external-tool execution. A command/action PolicyEngine is not required for this Stage 1 scope. Internal checks may enforce data-handling, storage, path, and vault invariants; they must not imply permission to execute consequential actions.

## Stage 1 interfaces

Keep the core modular but minimal. Candidate internal boundaries are:

- CaptureInput / CaptureResult
- RedactionEngine
- OutputProcessor
- ArtifactStore
- SummaryBuilder
- RetrievalService
- LocalMetrics

Do not freeze public APIs or add dependencies until the relevant implementation task contract and owner-approved requirements are complete. A future ModelAdapter or host-integration interface is deferred and must not introduce Stage 1 network behavior.

## Platform strategy

Start with a Rust standalone CLI on Linux as the first validated target. Keep the core independent of CLI parsing internally. Do not claim Windows, macOS, or Android support until their platform-specific builds and tests pass. Stage 1 has no cloud service, background daemon, remote sync, or outbound traffic.

## Key design risks

- Secret detection and redaction can miss sensitive content or redact benign content.
- Summary generation can omit critical context.
- Extra processing can cost more than it saves.
- Storage failure, corruption, concurrency, and path races can expose or lose data.
- Vault key lifecycle, access control, retention, and deletion are security-critical.
- Provider APIs and model integrations are outside the Stage 1 trust boundary.

## Implementation gates still to resolve

The high-level owner decisions are approved. Before implementation, task contracts must resolve the specific technical details still open in the Stage 1 specification, including vault cryptography and key lifecycle, detector patterns, parser grammars and scope, summary schema and range units, size limits, retention and permissions, CLI syntax, dependency selection, and exact test commands. Recommendations in research reports do not approve dependencies or change owner decisions.
