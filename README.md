# OpenAgent Efficiency

**Open-source, local-first AI workflow resource-optimization engine.**

OpenAgent Efficiency (working name) explores how to reduce unnecessary computation, repeated context, and oversized tool-output transfer in AI-assisted workflows without silently sacrificing correctness, traceability, privacy, or user control.

## Project status

**Stage:** Pre-development / technical discovery.  
**This repository currently contains planning documents, not a working product.** No token-saving percentage, compatibility claim, or production readiness is asserted.

## Goals

- Reduce redundant context, repeated file reads, and unnecessary tool-output transfer.
- Keep the redacted representation and its source references available for targeted retrieval.
- Preserve unredacted original bytes only for explicitly opted-in scopes in a local encrypted vault, after the required security and lifecycle controls are specified and implemented.
- Prefer deterministic local operations when they are sufficient.
- Keep the Stage 1 core offline, local-only, and independent of model-provider services.
- Measure total task cost, latency, and quality—not just shortened text.
- Remain usable without a paid AI API for core local functions.

## Non-goals for the first milestone

- Building a general-purpose autonomous agent.
- Executing arbitrary shell commands, processes, or external actions.
- Sending captured content, summaries, diagnostics, or telemetry to external services.
- Provider integrations, remote synchronization, or a cloud service.
- Guaranteeing a fixed token or cost reduction.
- Running large local models on every device.

## Stage 1 MVP boundary

The approved MVP is Stage 1 only: a Rust, local-first standalone CLI, with Linux as the first validated target. Its intended core lifecycle is:

1. Capture tool output and the minimum required metadata.
2. Detect and redact likely secrets before persistence. Detection and redaction are imperfect and must not be described as a guarantee.
3. Persist the redacted representation by default using local storage.
4. Preserve original bytes only when the user explicitly opts in for a defined scope and the local encrypted-vault, key-handling, access, retention, and deletion requirements are met.
5. Process supported formats deterministically, create traceable summaries, and retrieve bounded source ranges.
6. Fail closed when safe processing or retrieval cannot be established; never bypass redaction by silently falling back to unredacted content.

Stage 1 does not execute commands or processes, access external networks, send telemetry, integrate model providers, or synchronize remotely. Exact-recovery behavior is not available for content that was not explicitly opted in and safely stored in the encrypted vault.

## Later phases

CLI integrations beyond the standalone Stage 1 core, model adapters, provider routing, and platform expansion are later-phase work. They are not part of the approved Stage 1 MVP and require their applicable design, privacy, security, and owner-approval gates.

## Planned documents

- [Project vision](docs/PROJECT_VISION.md)
- [Architecture](docs/ARCHITECTURE.md)
- [MVP roadmap](docs/MVP_ROADMAP.md)
- [Feature matrix](docs/FEATURE_MATRIX.md)
- [Repository audit](docs/REPOSITORY_AUDIT.md)
- [License review](docs/LICENSE_REVIEW.md)
- [Benchmark plan](docs/BENCHMARK_PLAN.md)
- [Security model](docs/SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## Principles

1. Redacted output is the default persisted representation; raw preservation is a narrowly scoped, explicit opt-in through a local encrypted vault.
2. Secret detection and redaction are imperfect; never claim that they guarantee removal of every secret.
3. Summaries must be traceable to stored source ranges. Traceability does not imply byte-for-byte recovery of unredacted input.
4. Optimize only when evidence shows it is safe and useful.
5. Never confuse fewer visible characters with lower total model cost.
6. Stage 1 has no command/process execution, outbound network traffic, provider integration, telemetry, or remote sync.
7. Report test evidence honestly; do not claim implementation or validation from specifications alone.

## License

The intended project license is Apache-2.0, subject to adding the official license text and reviewing third-party component licenses before distribution. See [LICENSE_REVIEW.md](docs/LICENSE_REVIEW.md).

## Contributing

The project is in discovery. Please open an issue before proposing large implementation changes.

## Project memory and continuity

The project continuity records are maintained in Git:
- [Current project state](docs/PROJECT_STATE.md)
- [Project history](docs/PROJECT_HISTORY.md)
- [Decision log](docs/DECISION_LOG.md)
- [Issues and solutions](docs/ISSUES_SOLUTIONS.md)
- [Execution plan](docs/EXECUTION_PLAN.md)
- [Verification log](docs/VERIFICATION_LOG.md)
- [Project memory protocol](docs/PROJECT_MEMORY_SYSTEM.md)

Read the state and memory protocol before starting work. Verify live GitHub state and owner-approved decisions. At every session close, record material work, failures, fixes, evidence, and next steps. The continuity system is maintained through explicit reports and Git updates; no background auto-recording is implied. Open PRs are proposals, not accepted project state.

## Arena operations and agent continuity

The five Arena roles A1–A5 are tracked separately from session IDs and actual branch names. The records preserve historical branch/PR evidence; they do not prove that any Arena runtime is currently alive:
- [Arena registry](reports/arena-operations/ARENA_REGISTRY.md)
- [Task ledger](reports/arena-operations/ARENA_TASK_LEDGER.md)
- [Activity log](reports/arena-operations/ARENA_ACTIVITY_LOG.md)
- [Integration and conflicts](reports/arena-operations/ARENA_INTEGRATION_LOG.md)
- [Handover log](reports/arena-operations/ARENA_HANDOVER_LOG.md)
- [Report index](reports/arena-operations/ARENA_REPORT_INDEX.md)
- [Failures and recoveries](reports/arena-operations/ARENA_FAILURES_AND_RECOVERIES.md)

Additional Arena continuity controls:
- [Arena prompt archive](reports/arena-operations/ARENA_PROMPT_ARCHIVE.md)
- [Arena environment and session log](reports/arena-operations/ARENA_ENVIRONMENT_LOG.md)
- [Required Arena session report template](reports/arena-operations/templates/ARENA_SESSION_REPORT.md)
- [Evidence index](reports/arena-operations/ARENA_EVIDENCE_INDEX.md)

## Integrity and independent review

- [Memory integrity checklist](docs/MEMORY_INTEGRITY_CHECKLIST.md)
- [Arena independent review ledger](reports/arena-operations/ARENA_REVIEW_LEDGER.md)
