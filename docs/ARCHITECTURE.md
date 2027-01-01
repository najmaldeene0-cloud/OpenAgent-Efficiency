# Architecture (Proposed)

**Status:** Draft. This document describes boundaries to validate, not implemented components.

## Design overview

```text
CLI / API / future UI
        |
Task integration adapter
        |
Output & Context Engine
  |        |         |
Parser   Policy   Summarizer interface
  |        |         |
Artifact Store ---- Retrieval
        |
Metrics / Benchmark recorder

Optional integrations (later):
- Local model adapter
- External provider adapters
- IDE / coding-agent hooks
- Android execution bridge
```

## Core modules

### 1. Capture
Accepts tool output, metadata, exit code, timestamps, working directory identifier, and a content hash. It must avoid collecting secrets by default.

### 2. Artifact store
Stores original output locally with stable identifiers and integrity hashes. Storage format and retention policy remain to be selected. No automatic upload.

### 3. Structured processors
Use deterministic parsers first for known formats (test reports, compiler diagnostics, JSON, diffs). Unknown text must not be aggressively discarded.

### 4. Summary interface
Produces a compact representation with references to original artifact ranges. Summarization may be deterministic in MVP; model-based summarization is optional and later.

### 5. Retrieval
Fetches exact ranges or complete artifacts when a consumer requests details. Retrieval must preserve ordering and indicate missing/truncated content.

### 6. Policy and approval
Separates read-only operations from actions that modify files, install packages, execute arbitrary commands, or access the network. Sensitive actions require explicit approval from the host application/user.

### 7. Metrics
Records input/output token estimates where available, bytes, call counts, cache metadata when available, latency, retries, task outcome, and evaluation result. Estimates must be labelled as estimates.

## Interfaces

Keep the core provider-neutral. Define stable interfaces for:
- ArtifactStore
- OutputProcessor
- SummaryProvider
- RetrievalProvider
- PolicyEngine
- MetricsSink
- ModelAdapter (later milestone)

## Platform strategy

Start with a portable core and CLI on a developer computer. Android is a later adapter/host target; do not assume an Android app can execute arbitrary shell commands or access all files. Windows and Linux support should follow the core's portability tests.

## Key design risks

- Summaries can omit critical context.
- Extra summarization calls can cost more than they save.
- Compression can reduce prompt-cache reuse.
- Sensitive data can leak into artifacts or logs.
- Provider APIs expose different token and cache accounting.
- Mobile background execution and memory limits vary by device.

## Decisions still open

Language/runtime, database or file-store format, plugin protocol, hook integrations, and exact API schema will be selected after repository and dependency audits.
