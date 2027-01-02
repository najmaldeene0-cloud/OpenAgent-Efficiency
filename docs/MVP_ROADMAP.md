# MVP Roadmap

## Stage 0 — Discovery (current)

- [ ] Complete requirements traceability against the approved owner decisions.
- [ ] Audit candidate repositories, code, maintenance, dependencies, and licenses.
- [ ] Complete the Stage 1 architecture, storage, redaction, and security contracts.
- [ ] Define deterministic fixtures and applicable V0–V3 test plans.
- [ ] Resolve implementation-blocking technical gates without changing approved owner decisions.

**Exit gate:** Stage 1 contracts, task ownership, acceptance criteria, and test evidence requirements are reviewable and internally consistent.

## Stage 1 — Local output engine (approved MVP)

- [ ] Implement a Rust standalone local CLI; Linux is the first validated target.
- [ ] Capture tool output and minimum required metadata without collecting unnecessary sensitive data.
- [ ] Detect and redact likely secrets before persistence; document false-positive and false-negative limitations.
- [ ] Persist the redacted representation by default.
- [ ] Implement exact-original preservation only for explicitly opted-in scopes through a local encrypted vault, after key handling, access, retention, and deletion controls are specified and tested.
- [ ] Use local SQLite metadata and separate payload files with stable opaque identifiers, integrity verification, atomic writes, and path/symlink containment.
- [ ] Parse only the supported deterministic formats defined by the approved implementation contract.
- [ ] Generate structured summaries with traceable references to the stored representation.
- [ ] Retrieve bounded source ranges while preserving ordering and reporting missing, truncated, or unavailable content.
- [ ] Add unit, integration, privacy, security, corruption, failure-mode, and regression tests for the Stage 1 requirements.
- [ ] Keep Stage 1 offline/local-only: no outbound traffic, telemetry, provider integration, remote sync, command execution, process execution, or background daemon.

**Exit gate:** applicable V1–V3 acceptance criteria pass with recorded evidence. Exact recovery is tested only for explicitly opted-in vault scopes; it is not promised for default redacted artifacts. No performance or savings claim is made at this gate.

## Stage 2 — Tool integrations

- [ ] Define and review one integration contract at a time.
- [ ] Evaluate an MCP or other host adapter as a separate integration, not as part of the Stage 1 core.
- [ ] Require explicit data-flow, privacy, security, compatibility, and owner-approval gates before enabling any integration.
- [ ] Keep the standalone local core usable without integrations.

## Stage 3 — Benchmark and quality gate

- [ ] Run baseline and optimized variants on the same defined tasks.
- [ ] Measure total model input/output, calls, retries, cache effects, latency, and cost where observable.
- [ ] Evaluate task correctness using tests and review criteria.
- [ ] Retain raw benchmark results and document regressions and unsuitable workloads.
- [ ] Use equivalent inputs, model/provider/tokenizer settings, environment, and quality rubric across comparisons.

**Exit gate:** reproducible V4 evidence supports any published efficiency claim, including negative results and quality non-regression assessment.

## Stage 4 — Optional model routing

- [ ] Define a provider-neutral adapter interface only when justified by evidence.
- [ ] Evaluate local-model adapters where practical.
- [ ] Consider external providers only as separately approved, explicit opt-in adapters.
- [ ] Disclose provider, data categories, destination, purpose, and estimated cost before use.
- [ ] Never require a paid API for the Stage 1 core.

## Stage 5 — Platform expansion

- [ ] Validate Windows and macOS builds and tests before claiming support.
- [ ] Conduct an Android feasibility prototype and permission review.
- [ ] Add a user-facing interface only after core APIs stabilize.

## Release policy

Do not call a milestone complete unless its applicable tests, known limitations, and reproducible instructions are included. Do not publish savings claims without the V4 benchmark methodology, raw results, and quality assessment.
