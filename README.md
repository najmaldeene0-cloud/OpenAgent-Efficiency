# OpenAgent Efficiency

**Open-source AI resource optimization and local task execution engine.**

OpenAgent Efficiency (working name) is a local-first project exploring how to reduce the total cost and unnecessary work involved in AI-assisted tasks without silently sacrificing correctness, traceability, privacy, or user control.

## Project status

**Stage:** Pre-development / technical discovery.  
**This repository currently contains planning documents, not a working product.** No token-saving percentage, compatibility claim, or production readiness is asserted.

## Goals

- Reduce redundant context, repeated file reads, and unnecessary tool-output transfer.
- Keep original tool outputs available and retrieve details on demand.
- Prefer deterministic local operations when they are sufficient.
- Support optional local and external model providers through replaceable interfaces.
- Require explicit approval for sensitive actions.
- Measure total task cost, latency, and quality—not just shortened text.
- Remain usable without a paid AI API for core local functions.

## Non-goals for the first milestone

- Building a general-purpose autonomous agent.
- Replacing existing coding assistants.
- Guaranteeing a fixed token or cost reduction.
- Running large local models on every device.
- Shipping a cloud service or requiring a central server.

## Initial MVP

A small local engine that captures tool output, stores the full original, creates a structured and reversible summary, and supports targeted retrieval. It will be tested first with deterministic fixtures and then with real development tasks.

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

1. Preserve originals; summaries must be traceable and recoverable.
2. Optimize only when evidence shows it is safe and useful.
3. Never confuse fewer visible characters with lower total model cost.
4. Keep provider credentials out of logs and source control.
5. Make network use and sensitive actions explicit.
6. Report test evidence honestly.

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

## Arena operations and agent continuity

The five Arena roles A1–A5 are tracked separately from session IDs and actual branch names. The records preserve historical branch/PR evidence; they do not prove that any Arena runtime is currently alive:
- [Arena registry](reports/arena-operations/ARENA_REGISTRY.md)
- [Task ledger](reports/arena-operations/ARENA_TASK_LEDGER.md)
- [Activity log](reports/arena-operations/ARENA_ACTIVITY_LOG.md)
- [Integration and conflicts](reports/arena-operations/ARENA_INTEGRATION_LOG.md)
- [Handover log](reports/arena-operations/ARENA_HANDOVER_LOG.md)
- [Report index](reports/arena-operations/ARENA_REPORT_INDEX.md)
- [Failures and recoveries](reports/arena-operations/ARENA_FAILURES_AND_RECOVERIES.md)

Read the state and memory protocol before starting work. Verify live GitHub state and owner-approved decisions. At every session close, record material work, failures, fixes, evidence, and next steps. The memory records are merged into `main` through PR #8 (with final corrections from PR #10 and post-merge state correction PR #11). No background auto-recording is implied; coordinator/agent reports and explicit Git updates are still required.


Additional Arena continuity controls:
- [Arena prompt archive](reports/arena-operations/ARENA_PROMPT_ARCHIVE.md)
- [Arena environment and session log](reports/arena-operations/ARENA_ENVIRONMENT_LOG.md)
- [Required Arena session report template](reports/arena-operations/templates/ARENA_SESSION_REPORT.md)
- [Evidence index](reports/arena-operations/ARENA_EVIDENCE_INDEX.md)


## Integrity and independent review
- [Memory integrity checklist](docs/MEMORY_INTEGRITY_CHECKLIST.md)
- [Arena independent review ledger](reports/arena-operations/ARENA_REVIEW_LEDGER.md)
