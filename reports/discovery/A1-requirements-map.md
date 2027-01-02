# TASK-001 — Requirements Map and Decision Register (A1)

- **Agent:** A1 — Architect & task planner
- **Task:** `TASK-001-requirements-map` ([TASKS/TASK-001-requirements-map.md](../../TASKS/TASK-001-requirements-map.md))
- **Status:** READY FOR REVIEW (analysis complete; decision-dependent items explicitly withheld)
- **Verification level:** V0 — documentation, links, consistency, traceability. No runtime behavior claimed, no tests executed.
- **Base commit analyzed:** `715eec9d951e6480cb0d53ce3705d34dca9cf344` (`origin/main` at time of analysis)

---

## 1. Method, authority and scope of this report

Every requirement below is derived from an existing file in this repository and carries its exact source path and section. No product requirement is invented. Items that are hypotheses, proposals, or governance rules are explicitly marked as such rather than presented as product requirements.

**Rule applied on ambiguity:** where documents conflict or a decision is absent, this report records the conflict/gap and stops the affected derivation instead of selecting an interpretation. Section 10 lists the derivations deliberately withheld.

### 1.1 Files read (all 19 files present in the repository; no inaccessible files)

| # | Path | Role in this analysis |
|---|---|---|
| 1 | `README.md` | Project statement, goals, non-goals, initial MVP, principles, provisional license |
| 2 | `AGENTS.md` | Authority, branch/write safety, required task contract, completion evidence, stop conditions |
| 3 | `CONTRIBUTING.md` | Contribution quality expectations, licensing statement |
| 4 | `docs/PROJECT_VISION.md` | Problem, users, product principles, initial scope, MVP success criteria, out of scope |
| 5 | `docs/ARCHITECTURE.md` | Proposed module boundaries, interfaces, platform strategy, listed open decisions |
| 6 | `docs/MVP_ROADMAP.md` | Stages 0–5, exit gates, release policy |
| 7 | `docs/FEATURE_MATRIX.md` | Candidate sources / inspiration, proposed treatment (explicitly "Initial hypotheses") |
| 8 | `docs/BENCHMARK_PLAN.md` | Baseline/optimized protocol, metrics, workload categories, quality safeguards, reporting |
| 9 | `docs/SECURITY.md` | Defaults, execution safety, storage, threats to test |
| 10 | `docs/REPOSITORY_AUDIT.md` | Candidate list (unverified leads), required audit fields, audit table (all Pending) |
| 11 | `docs/LICENSE_REVIEW.md` | Provisional Apache-2.0, pre-license checklist, third-party code policy |
| 12 | `docs/ARENA_TEAM_PLAYBOOK.md` | Five-agent operating model, branch/PR convention, verification levels V0–V4, collision rules |
| 13 | `docs/ARENA_TASK_TEMPLATE.md` | Mandatory task contract fields, task quality rule |
| 14 | `docs/ARENA_ROLE_PROMPTS.md` | A1–A5 responsibilities and boundaries |
| 15 | `TASKS/TASK-001-requirements-map.md` | This task's contract, allowlist, acceptance criteria, verification |
| 16 | `TASKS/TASK-002-ecosystem-audit.md` | A2 contract (read-only reference) |
| 17 | `TASKS/TASK-003-repository-recon.md` | A3 contract (read-only reference) |
| 18 | `TASKS/TASK-004-test-strategy.md` | A4 contract (read-only reference) |
| 19 | `TASKS/TASK-005-security-review.md` | A5 contract (read-only reference) |

**Actual repository state:** 19 Markdown files only; no source code, dependency manifests, build system, tests, CI workflows, or `LICENSE` file. This is consistent with `README.md` ("This repository currently contains planning documents, not a working product") and `docs/REPOSITORY_AUDIT.md` (status "Not yet completed"). Verified by file inventory (`find . -path ./.git -prune -o -type f -print`).

### 1.2 Status labels used in the tables

- **STATED** — explicitly required by repository documentation.
- **HYPOTHESIS** — documented as a hypothesis to verify, not an accepted requirement (`docs/FEATURE_MATRIX.md`).
- **PROPOSAL** — suggested design/roadmap item whose scope or timing is not frozen.
- **GOVERNANCE** — rule about the AI-agent workflow or repository process, not a runtime product requirement.

### 1.3 Stage labels

`S1` = `docs/MVP_ROADMAP.md` Stage 1 (Local output engine); `S2` = Stage 2 (CLI and integrations); `S3` = Stage 3 (Benchmark and quality gate); `S4` = Stage 4 (Optional model routing); `S5` = Stage 5 (Platform expansion); `S0` = Stage 0 (Discovery). Where the roadmap is silent on stage, the mapping is marked `UNMAPPED` rather than guessed.

---

## 2. Requirement groups

### 2.1 Functional requirements (FR)

| ID | Requirement (as stated in sources) | Source path + section | Observable acceptance criterion | Stage | Status |
|---|---|---|---|---|---|
| FR-01 | Capture tool output together with metadata, exit code, timestamps, working directory identifier, and a content hash; avoid collecting secrets by default. | `docs/ARCHITECTURE.md` §Core modules 1; `docs/MVP_ROADMAP.md` Stage 1 ("Capture output and exit status"); `docs/SECURITY.md` §Execution safety ("Capture exit status and output") | Given a tool output plus its metadata, the engine records the output, exit status, timestamp, working-directory identifier, and content hash as one capture record; default capture behavior does not collect secrets. **See C1 — secret handling vs. full-original retention is unresolved.** | S1 | STATED |
| FR-02 | Store the full original output locally with stable identifiers and integrity hashes; no automatic upload. | `docs/ARCHITECTURE.md` §Core modules 2; `README.md` §Initial MVP, §Principles 1; `docs/PROJECT_VISION.md` §6.1; `docs/MVP_ROADMAP.md` Stage 1; `docs/SECURITY.md` §Defaults | A stored artifact is addressable by a stable ID, carries an integrity hash that detects modification, and its original output is recoverable byte-for-byte (or with a documented encoding guarantee); storing it makes no network request. | S1 | STATED |
| FR-03 | Use deterministic parsers first for known formats (test reports, compiler diagnostics, JSON, diffs); unknown text must not be aggressively discarded. | `docs/ARCHITECTURE.md` §Core modules 3; `docs/MVP_ROADMAP.md` Stage 1 ("Parse common compiler/test output deterministically"); `README.md` §Goals ("Prefer deterministic local operations when they are sufficient") | For each declared known format, repeated parsing of identical input yields identical structured output; input of unknown format is preserved rather than aggressively dropped. Exact format list is not frozen (see G6). | S1 | STATED |
| FR-04 | Produce a compact structured summary with references to ranges of the original artifact; summarization may be deterministic in MVP, model-based summarization is optional and later. | `docs/ARCHITECTURE.md` §Core modules 4; `docs/MVP_ROADMAP.md` Stage 1; `README.md` §Initial MVP; `docs/PROJECT_VISION.md` §6.2; `docs/BENCHMARK_PLAN.md` §Quality safeguards | Summary output is structured, smaller than the original on suitable inputs, and every summary reference resolves to a range in the stored original; required error signals, exit status, paths, and relevant line references are retained. | S1 | STATED |
| FR-05 | Retrieve exact source ranges or complete artifacts on demand; preserve ordering and indicate missing/truncated content. | `docs/ARCHITECTURE.md` §Core modules 5; `README.md` §Goals; `docs/MVP_ROADMAP.md` Stage 1; `docs/BENCHMARK_PLAN.md` §Quality safeguards | A range request returns the exact ordered slice of the original artifact; if the requested range is absent or truncated, the response explicitly signals that condition rather than returning a silent partial result. | S1 | STATED |
| FR-06 | Make failure cases visible and fall back to the original output; trigger full retrieval on ambiguity or missing evidence; record every fallback. | `docs/PROJECT_VISION.md` §6.6; `docs/BENCHMARK_PLAN.md` §Quality safeguards; `docs/ARCHITECTURE.md` §Core modules 5 | On processing failure, ambiguity, or missing evidence, the consumer receives the full original output and the fallback event is recorded with its reason. Trigger conditions are not fully defined (see G10). | S1 | STATED |
| FR-07 | Provide a minimal CLI, one integration with a real tool workflow, configuration with safe defaults, and structured logs with secret redaction. | `docs/MVP_ROADMAP.md` Stage 2 | A minimal CLI exists; at least one real tool workflow integration is exercised; configuration defaults are safe; structured logs redact likely secrets. Which tool/host is undecided (see G9). | S2 | STATED |
| FR-08 | Keep the core provider-neutral and define stable interfaces for `ArtifactStore`, `OutputProcessor`, `SummaryProvider`, `RetrievalProvider`, `PolicyEngine`, `MetricsSink`, and `ModelAdapter` (later milestone). | `docs/ARCHITECTURE.md` §Interfaces; `docs/PROJECT_VISION.md` §4 ("Composable", "Provider-independent"); `docs/MVP_ROADMAP.md` Stage 4 | Core modules depend on the declared interfaces, not on a specific model provider or host; exact signatures are not yet defined (see G1, C4). | S1/S4 | STATED (interfaces), UNSPECIFIED (signatures) |
| FR-09 | Separate read-only operations from actions that modify files, install packages, execute arbitrary commands, or access the network; sensitive actions require explicit approval from the host application/user. | `docs/ARCHITECTURE.md` §Core modules 6; `README.md` §Goals; `docs/PROJECT_VISION.md` §4 ("Safe by default"); `docs/SECURITY.md` §Execution safety | An operation is classified read-only or sensitive; a sensitive action does not proceed until explicit approval is given. **See C4 — whether PolicyEngine belongs to MVP or to future execution adapters is unresolved.** | S2+/future | STATED |
| FR-10 | Record input/output token estimates where available, bytes, call counts, cache metadata when available, latency, retries, task outcome, and evaluation result; label estimates as estimates. | `docs/ARCHITECTURE.md` §Core modules 7; `docs/BENCHMARK_PLAN.md` §Metrics; `docs/MVP_ROADMAP.md` Stage 3 | Each recorded run emits the listed fields; any estimated value carries an explicit estimate label; unavailable provider fields are recorded as unavailable, not as zero. | S3 | STATED |
| FR-11 | Run baseline and optimized variants on the same task, inputs, model/provider, model settings, and environment; repeat trials where practical and record variance; publish reproducible results including negative results. | `docs/BENCHMARK_PLAN.md` §Baseline vs optimized, §Reporting; `docs/MVP_ROADMAP.md` Stage 3; `docs/PROJECT_VISION.md` §6 | Controlled baseline/optimized pairs are executed with identical inputs and settings; raw measurements, repetitions, failures, and negative/neutral results are published. | S3 | STATED |
| FR-12 | Support optional local and external model providers through replaceable interfaces; add local-model adapter where practical and external providers as opt-in adapters; show provider, estimated cost, and data destination before use; never require a paid API for core local features. | `README.md` §Goals, §Non-goals; `docs/MVP_ROADMAP.md` Stage 4; `docs/PROJECT_VISION.md` §4, §5; `docs/ARCHITECTURE.md` §Interfaces | Core local functions run without any paid API; enabling an external provider is explicit and preceded by provider identity, estimated cost, and data destination. **See C5 on milestone placement.** | S4 | STATED (capability), UNRESOLVED (timing) |
| FR-13 | Portable core independent of Android-specific APIs; CLI on a developer computer; Windows and Linux packaging following portability tests; Android feasibility prototype and permission review; user-facing interface only after core APIs stabilize. | `docs/PROJECT_VISION.md` §4 ("Portable"); `docs/ARCHITECTURE.md` §Platform strategy; `docs/MVP_ROADMAP.md` Stage 5; `docs/FEATURE_MATRIX.md` (Android row) | Core passes portability tests on Windows and Linux; Android work produces a feasibility/permission report rather than an assumed shell-execution capability; no UI ships before stable core APIs. | S5 | STATED |
| FR-14 | Expose libraries, CLI, and APIs before committing to a single UI. | `docs/PROJECT_VISION.md` §4 ("Composable"); `docs/ARCHITECTURE.md` §Design overview diagram | Core functionality is reachable via library API and CLI; no single UI is a prerequisite for core use. | S1/S2 (UNMAPPED split) | STATED |

### 2.2 Non-functional requirements (NFR)

| ID | Requirement | Source path + section | Observable acceptance criterion | Stage | Status |
|---|---|---|---|---|---|
| NFR-01 | Local-first: core storage, filtering, measurement, and retrieval work without a cloud service or central server; core local functions usable without a paid AI API. | `README.md` §Goals, §Non-goals; `docs/PROJECT_VISION.md` §4; `docs/ARCHITECTURE.md` §Core modules 2; `docs/MVP_ROADMAP.md` Stage 4; `docs/PROJECT_VISION.md` §7 | With network access disabled and no provider credentials configured, capture, storage, filtering, retrieval, and measurement operate normally. | S1–S4 | STATED |
| NFR-02 | Reversibility and integrity: originals recoverable byte-for-byte (or documented encoding guarantee); summaries traceable to source artifacts; exit codes and error diagnostics preserved. | `docs/PROJECT_VISION.md` §6.1, §6.2; `README.md` §Principles 1; `docs/ARCHITECTURE.md` §2, §4; `docs/BENCHMARK_PLAN.md` §Quality safeguards; `CONTRIBUTING.md` §Quality expectations | Recovered original matches the captured bytes (or documented encoding); summary references resolve; exit codes and error diagnostics survive summarization. | S1 | STATED |
| NFR-03 | Optimize complete workflow cost, not visible text length: context sent downstream decreases on suitable tasks; total task cost does not increase after extra calls, cache effects, and retries; no numerical savings target until baseline measured; output-character reduction is not a substitute for end-to-end savings. | `README.md` §Goals, §Principles 3; `docs/PROJECT_VISION.md` §1, §2, §6.3, §6.4; `docs/BENCHMARK_PLAN.md` §Reporting; `docs/MVP_ROADMAP.md` Release policy; `AGENTS.md` §Quality and security | On the defined benchmark, downstream context decreases and total measured cost is ≤ baseline; no fixed percentage is promised in documentation or code before baseline evidence exists. | S3 | STATED |
| NFR-04 | Task correctness is non-inferior to baseline within a predeclared evaluation method. | `docs/PROJECT_VISION.md` §6.5; `docs/BENCHMARK_PLAN.md` §Metrics, §Objective | Predeclared correctness checks (tests, review criteria) are run on baseline and optimized variants with no regression before claiming success. Evaluation method is not yet predeclared (see G2). | S3 | STATED |
| NFR-05 | Portability: core independent of Android-specific APIs; Windows and Linux support follow core portability tests. | `docs/PROJECT_VISION.md` §4; `docs/ARCHITECTURE.md` §Platform strategy | Core test suite executes on the declared target platforms without platform-specific branches in core (target platforms not yet selected, see G1). | S5 | STATED |
| NFR-06 | Honest, reproducible verification evidence: publish task definitions, environment, model/provider/version, raw measurements, repetitions, failures; report negative/neutral results; distinguish `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`; V0–V4 levels not conflated. | `docs/BENCHMARK_PLAN.md` §Reporting; `docs/ARENA_TEAM_PLAYBOOK.md` §6; `AGENTS.md` §Required completion evidence; `docs/MVP_ROADMAP.md` Release policy; `README.md` §Principles 6 | Every reported result attaches exact commands, environment/versions, exit codes, and raw artifacts; passing V0/V1/V2/V3 never implies passing V4; unrun checks are labelled `BLOCKED` or `NOT RUN`. | All | STATED / GOVERNANCE |
| NFR-07 | License and provenance compliance: Apache-2.0 intended (provisional); official unmodified license text, copyright/NOTICE handling, third-party inventory, and per-dependency license/version record before distribution; no code copied from unlicensed repositories. | `README.md` §License; `docs/LICENSE_REVIEW.md`; `docs/REPOSITORY_AUDIT.md` §Important; `docs/FEATURE_MATRIX.md` §Evaluation rubric; `CONTRIBUTING.md` §License | Official Apache-2.0 text and NOTICE exist; every copied/adapted file and dependency has a recorded SPDX identifier and obligations; no unlicensed code is vendored. All checklist items currently unchecked. | Pre-distribution | STATED |
| NFR-08 | Unit tests for truncation, encoding, large output, and corruption. | `docs/MVP_ROADMAP.md` Stage 1 | Executed unit tests cover each of the four named failure classes and report observed results. | S1 | STATED |
| NFR-09 | Small reviewable changes; no unapproved dependencies; tests for behavior changes; preserve existing behavior unless explicitly authorized; no unsupported performance, token-saving, compatibility, or security claims. | `AGENTS.md` §Quality and security; `CONTRIBUTING.md` §Before contributing, §Quality expectations; `docs/ARENA_TEAM_PLAYBOOK.md` §5 | Dependency manifests unchanged without written approval; behavior changes carry tests; claims cite reproducible evidence. | All | GOVERNANCE |

### 2.3 Privacy and security requirements (PS)

| ID | Requirement | Source path + section | Observable acceptance criterion | Stage | Status |
|---|---|---|---|---|---|
| PS-01 | Local data stays local unless the user explicitly configures an external provider or sync; no automatic upload. | `docs/SECURITY.md` §Defaults; `docs/ARCHITECTURE.md` §Core modules 2; `README.md` §Principles 5 | Capture, storage, and retrieval perform zero outbound network operations by default; external destination is enabled only by explicit configuration. | S1+ | STATED |
| PS-02 | Redact likely secrets from logs and summaries; preserve originals only under an explicit local retention policy; avoid storing credentials in artifacts; avoid collecting secrets by default. | `docs/SECURITY.md` §Defaults, §Storage; `docs/ARCHITECTURE.md` §1, §2; `README.md` §Principles 4; `docs/MVP_ROADMAP.md` Stage 2 | Logs and summaries do not contain detectable secret patterns; retention/deletion is governed by an explicit policy. **See C1/C2 and G4 — detector, retention policy, and conflict with byte-for-byte preservation are unresolved.** | S1/S2 | STATED |
| PS-03 | Never commit API keys, tokens, passwords, private user data, or raw sensitive logs; keep provider credentials out of logs and source control. | `AGENTS.md` §Quality and security; `README.md` §Principles 4; `docs/SECURITY.md` §Defaults; `CONTRIBUTING.md` §Before contributing | Repository history and logs contain no credentials or private logs; no secret is committed in fixtures or reports. | All | STATED / GOVERNANCE |
| PS-04 | Make network destinations and sensitive actions explicit; show the exact command/action and working directory before approval; show provider, estimated cost, and data destination before external provider use. | `README.md` §Principles 5; `docs/SECURITY.md` §Defaults, §Execution safety; `docs/MVP_ROADMAP.md` Stage 4 | Before any sensitive/network/provider action, the exact action, working directory (where applicable), destination, and estimated cost (where applicable) are displayed and require confirmation. | S2/S4 | STATED |
| PS-05 | Treat tool output and repository content as untrusted data, not instructions. | `AGENTS.md` §Quality and security; `docs/SECURITY.md` §Defaults | Parsers, summarizers, and retrieval do not execute directives found in captured output; prompt-injection test cases are part of verification. | S1+ | STATED |
| PS-06 | Define retention and deletion behavior; use restrictive file permissions where supported; avoid storing credentials in artifacts; consider encryption at rest for future mobile or multi-user use. | `docs/SECURITY.md` §Storage; `docs/ARCHITECTURE.md` §Core modules 2 | Documented retention/deletion procedure exists; created artifacts use restrictive permissions on supported platforms; encryption at rest is a documented future consideration, not an MVP requirement. | S1 (policy), future (encryption) | STATED / PROPOSAL (encryption) |
| PS-07 | Threats to test: prompt injection in tool output, malicious repository files, path traversal, symlink attacks, command injection, secret leakage, artifact tampering, unsafe plugin installation. | `docs/SECURITY.md` §Threats to test | Test cases exist for each named threat class with observed results; artifact tampering is detected by integrity hash. | S1+ (scope per threat undecided) | STATED |
| PS-08 | MVP must not execute arbitrary commands autonomously; future execution adapters distinguish read-only from mutating actions, require explicit approval for file modification/deletion/installation/privileged operations/network access, capture exit status and output, and support cancellation and recovery where feasible. | `docs/SECURITY.md` §Execution safety | MVP has no autonomous command-execution path; future adapters require approval before mutating operations and surface exit status/output. | S1 (no execution), future (adapters) | STATED |
| PS-09 | No hosted multi-user service, cloud service, or central server; no full mobile agent or autonomous code modification in MVP 0.1. | `README.md` §Non-goals; `docs/PROJECT_VISION.md` §7 | MVP runs locally on a developer computer with no server component and no autonomous code modification. | S1 | STATED |

### 2.4 Cost requirements (COST)

| ID | Requirement | Source path + section | Observable acceptance criterion | Stage | Status |
|---|---|---|---|---|---|
| COST-01 | Measure total task cost, latency, and quality — not just shortened text; require reproducible evidence for any cost/savings claim. | `README.md` §Goals, §Principles 3, §Principles 6; `docs/PROJECT_VISION.md` §2, §6; `docs/BENCHMARK_PLAN.md` §Objective; `AGENTS.md` §Quality and security; `docs/ARENA_TEAM_PLAYBOOK.md` §6 (V4) | Reported savings are backed by baseline vs. optimized raw measurements under the same workload; no claim based on output-character reduction alone. | S3 | STATED |
| COST-02 | Metrics set: provider-reported input/output tokens where possible; cached input tokens and cache read/write costs when exposed; model calls, tool calls, retries, repair loops; estimated and actual monetary cost clearly distinguished; bytes captured/stored/summarized/sent downstream; wall-clock time and local CPU/RAM; task success, test pass rate, defects, human review findings. Estimates must be labelled as estimates. | `docs/BENCHMARK_PLAN.md` §Metrics; `docs/ARCHITECTURE.md` §Core modules 7 | Every benchmark run records the applicable fields with units and an estimate/actual flag; missing provider fields are marked unavailable. Actual monetary cost requires provider pricing source (see G7). | S3 | STATED |
| COST-03 | Five benchmark workload categories: (1) large compiler/build logs, (2) test output with many repeated successes and few failures, (3) large file inspection needing only selected ranges, (4) multi-step debugging with retrieval of previously summarized output, (5) small tasks where optimization overhead may exceed savings. | `docs/BENCHMARK_PLAN.md` §Workload categories | Benchmark suite contains at least one defined task per category; category 5 explicitly checks for regressions from overhead. Concrete tasks are not yet defined (see G2). | S3 | STATED |
| COST-04 | No numerical savings target until baseline is measured; report negative or neutral results; do not compare token estimates from different tokenizers as exact equivalents; publish methodology and raw results. | `docs/PROJECT_VISION.md` §6 ("No numerical savings target is promised until a baseline is measured"); `docs/BENCHMARK_PLAN.md` §Quality safeguards, §Reporting; `docs/MVP_ROADMAP.md` Release policy | No document or test asserts a fixed percentage; negative/neutral runs are retained in published results; tokenizer identity is recorded when comparing token counts. | S3 | STATED |
| COST-05 | Candidate-treatment hypotheses: reimplement provider-neutral context-efficiency principles; evaluate delegate reading and avoid extra model calls unless worthwhile by measuring total calls and cost; reuse ideas for tool-output compaction with reversible local artifact references; adapter layer for hooks, not a hard dependency; model routing as a later optional module; Android as feasibility study only. | `docs/FEATURE_MATRIX.md` (all rows, header: "Initial hypotheses; verify each item against source code before implementation") | Each candidate hypothesis is verified against source and license before any reuse decision; no hypothesis is treated as an accepted requirement. | S0/S2/S4/S5 | HYPOTHESIS |

### 2.5 Usability / operator experience requirements (UX)

| ID | Requirement | Source path + section | Observable acceptance criterion | Stage | Status |
|---|---|---|---|---|---|
| UX-01 | Show provider, estimated cost, and data destination before using an external provider; make network destinations visible. | `docs/MVP_ROADMAP.md` Stage 4; `docs/SECURITY.md` §Defaults; `README.md` §Principles 5 | Prior to external provider use, all three items are displayed to the user. | S4 | STATED |
| UX-02 | Composable access via libraries, CLI, and APIs before committing to a single UI; minimal CLI; configuration with safe defaults; structured logs with secret redaction. | `docs/PROJECT_VISION.md` §4 ("Composable"); `docs/ARCHITECTURE.md` §Design overview; `docs/MVP_ROADMAP.md` Stage 2 | CLI and library entry points exist; default configuration requires no unsafe flag; structured logs are emitted with redaction. | S1/S2 | STATED |
| UX-03 | Visible failure cases, missing/truncated indicators, and recorded fallbacks to original output. | `docs/ARCHITECTURE.md` §Core modules 5; `docs/PROJECT_VISION.md` §6.6; `docs/BENCHMARK_PLAN.md` §Quality safeguards | Consumer can observe when a summary is incomplete or fell back, with the reason for fallback. | S1 | STATED |
| UX-04 | Intended users: developers using AI coding assistants; users running local models or local automation; teams needing transparent control over model routing and usage; integrators wanting reusable context/tool-output optimization components. | `docs/PROJECT_VISION.md` §3 | Design/integration docs address each user class; no claim is made that MVP 0.1 serves all four equally. | All | STATED (context) |

### 2.6 Workflow governance requirements (GOV — not product behavior)

Recorded for completeness; these constrain how tasks and PRs are executed, but are not engine features.

| ID | Requirement | Source |
|---|---|---|
| GOV-01 | GitHub repository is the only source of truth; read `README.md`, `AGENTS.md`, relevant `docs/`, and assigned task before acting; stop and report on conflicting instructions; human owner approves scope, architecture, dependencies, merges, releases, external/destructive actions. | `AGENTS.md` §Authority and source of truth |
| GOV-02 | Never commit/push/write directly to `main`; one isolated branch per task (`agent/<agent-id>/<task-id>-short-name`); start from latest `origin/main`; one task = one branch = one PR; no force-push, history rewrite, branch deletion, PR merge, settings change, or secret modification; fetch latest base and check conflicts before pushing. | `AGENTS.md` §Branch and write safety; `docs/ARENA_TEAM_PLAYBOOK.md` §4 |
| GOV-03 | Do not edit outside declared allowlist; exclusive file ownership; no overlapping tasks on the same file; shared interface/schema changes need a decision record and owner approval. | `AGENTS.md` §Branch and write safety; `docs/ARENA_TEAM_PLAYBOOK.md` §5 |
| GOV-04 | Every task contract must state: task ID, objective, context, dependencies, allowed paths, forbidden paths, expected outputs, acceptance criteria, test commands, evidence required, risks, stop conditions. If an essential item is missing, ask one focused clarification and do not start implementation. | `AGENTS.md` §Required task contract; `docs/ARENA_TASK_TEMPLATE.md` |
| GOV-05 | Completion report must include branch + PR URL, exact commit SHA, changed files + rationale, exact commands + versions + exit codes, test results with `PASS`/`FAIL`/`BLOCKED`/`NOT RUN`, reproduction steps/artifacts, limitations/risks/follow-up, and confirmation of path scope and secret hygiene. | `AGENTS.md` §Required completion evidence |
| GOV-06 | Stop and report if repository state differs materially from task assumptions, another agent edits an owned path, a secret/paid service/external account/destructive action is needed without approval, tests cannot be run with no approved alternative, requirements are ambiguous or contradictory, or scope/public interfaces would expand without approval. | `AGENTS.md` §Stop conditions |
| GOV-07 | Five-agent hybrid sequence: Phase 0 shared briefing → Phase 1 parallel discovery → Phase 2 decision gate (owner approves MVP scope; no implementation before) → Phase 3 bounded parallel implementation/validation → Phase 4 sequential integration → Phase 5 milestone gate. A3 does not implement product code in Phase 1; A5 coordinates but never merges; only the owner merges to `main`. | `docs/ARENA_TEAM_PLAYBOOK.md` §1–§3, §8 |
| GOV-08 | Task must declare required verification level V0–V4; passing a lower level does not imply passing a higher one; unavailable environment → `BLOCKED` or `NOT RUN`. | `docs/ARENA_TEAM_PLAYBOOK.md` §6 |

---

## 3. Reverse traceability index (source file → requirement IDs)

| Source file | Requirement IDs derived |
|---|---|
| `README.md` | FR-02, FR-04, FR-05, FR-09, FR-12, NFR-01, NFR-02, NFR-03, NFR-06, NFR-07, PS-01, PS-02, PS-03, PS-04, COST-01, GOV-01 |
| `AGENTS.md` | NFR-03, NFR-06, NFR-09, PS-03, PS-05, COST-01, GOV-01–GOV-06 |
| `CONTRIBUTING.md` | NFR-02, NFR-07, NFR-09, PS-03 |
| `docs/PROJECT_VISION.md` | FR-02, FR-04, FR-06, FR-08, FR-09, FR-12, FR-13, FR-14, NFR-01, NFR-02, NFR-03, NFR-04, NFR-05, PS-08, PS-09, COST-01, COST-04, UX-04 |
| `docs/ARCHITECTURE.md` | FR-01–FR-09, FR-12, FR-13, FR-14, NFR-01, NFR-02, NFR-05, PS-01, PS-02, PS-05, COST-02, UX-03, UX-02 |
| `docs/MVP_ROADMAP.md` | FR-01–FR-04, FR-07, FR-08, FR-10, FR-11, FR-12, FR-13, NFR-01, NFR-06, NFR-08, PS-02, PS-04, COST-01, UX-01, UX-02 |
| `docs/FEATURE_MATRIX.md` | COST-05 (HYPOTHESIS), FR-13, NFR-07 |
| `docs/BENCHMARK_PLAN.md` | FR-04, FR-05, FR-06, FR-10, FR-11, NFR-02, NFR-03, NFR-04, NFR-06, COST-01–COST-04, UX-03 |
| `docs/SECURITY.md` | FR-01, FR-09, PS-01–PS-08, UX-01 |
| `docs/REPOSITORY_AUDIT.md` | NFR-07 (audit requirements for candidates) |
| `docs/LICENSE_REVIEW.md` | NFR-07 |
| `docs/ARENA_TEAM_PLAYBOOK.md` | NFR-06, NFR-09, COST-01, GOV-02, GOV-03, GOV-07, GOV-08 |
| `docs/ARENA_TASK_TEMPLATE.md` | GOV-04 |
| `docs/ARENA_ROLE_PROMPTS.md` | GOV-07 (role boundaries) |
| `TASKS/TASK-001-requirements-map.md` | Scope/allowlist of this report; V0 verification |
| `TASKS/TASK-002..005-*.md` | Phase 1 parallel task ownership (read-only reference) |

---

## 4. Conflicts and tensions — STOP the affected derivation, do not guess

Each item below is a genuine inconsistency or unresolved tension between existing documents. No resolution is selected here.

### C1 — Capture minimization / secret avoidance vs. full-original byte-for-byte retention
- **Evidence A (full original):** `README.md` §Initial MVP ("stores the full original"), §Principles 1 ("Preserve originals; summaries must be traceable and recoverable"); `docs/PROJECT_VISION.md` §6.1 ("Original output can be recovered byte-for-byte (or with a documented encoding guarantee)"); `docs/MVP_ROADMAP.md` Stage 1 ("Store full original output locally").
- **Evidence B (do not collect secrets):** `docs/ARCHITECTURE.md` §Core modules 1 ("It must avoid collecting secrets by default"); `docs/SECURITY.md` §Defaults ("Redact likely secrets from logs and summaries; preserve originals only under explicit local retention policy"), §Storage ("Avoid storing credentials in artifacts").
- **Why it blocks:** When tool output contains a credential, "store full original" and "avoid collecting secrets by default / avoid storing credentials in artifacts" cannot both hold. The choice (reject capture, redact before storage and document the encoding/redaction guarantee, quarantine encrypted, or explicit opt-in full retention) changes FR-01, FR-02, NFR-02, PS-02, PS-06, and the storage/artifact ID design.
- **Affected:** FR-01, FR-02, NFR-02, PS-02, PS-06, NFR-08 (encoding test).
- **Status:** **STOPPED — owner decision required at Phase 2 decision gate.**

### C2 — "Preserve originals" vs. "avoid storing credentials in artifacts"
- **Evidence:** `docs/SECURITY.md` §Defaults permits preserving originals under an explicit local retention policy, while §Storage says "Avoid storing credentials in artifacts" without defining whether "original" includes secret-bearing tool output or whether redaction makes it a non-original.
- **Why it blocks:** Determines whether a redacted artifact still satisfies `docs/PROJECT_VISION.md` §6.1's recovery guarantee. Related to C1 but distinct (retention/redaction semantics vs. capture-time collection).
- **Status:** **STOPPED — owner decision required.**

### C3 — MVP 0.1 boundary: Stage 1 only vs. Stage 1 + Stage 2
- **Evidence A (Stage 1 core):** `README.md` §Initial MVP ("A small local engine that captures tool output, stores the full original, creates a structured and reversible summary, and supports targeted retrieval"); `docs/PROJECT_VISION.md` §5 ("The first milestone focuses on tool-output capture, structured summarization, local artifact storage, and selective retrieval"); `TASKS/TASK-004-...md` §Objective ("capture tool output, preserve the full original, create a structured/reversible summary, and support targeted retrieval").
- **Evidence B (Stage 2 included in "MVP" language):** `README.md` §Initial MVP continues "It will be tested first with deterministic fixtures and then with real development tasks"; `docs/MVP_ROADMAP.md` Stage 2 adds CLI, one real tool workflow integration, configuration, and structured logs with secret redaction; Stage 3 adds the benchmark and quality gate, and §Release policy defines milestone completion.
- **Why it blocks:** `docs/PROJECT_VISION.md` §6 says the MVP "succeeds only if, on a defined benchmark" cost and correctness criteria pass, yet the defined benchmark is Stage 3. So "MVP" variously means Stage 1, Stage 1+2, or Stages 1–3 depending on document. A3's implementation task and A4's test/benchmark scope depend on this.
- **Affected:** FR-07, FR-10, FR-11, NFR-03, NFR-04, NFR-08, PS-02, COST-01–COST-04, and all downstream task contracts.
- **Status:** **STOPPED — owner must declare the exact stage set included in MVP 0.1.**

### C4 — `PolicyEngine` as MVP core module vs. future execution adapter only
- **Evidence A:** `docs/ARCHITECTURE.md` §Core modules 6 defines "Policy and approval" as one of seven core modules and §Interfaces lists `PolicyEngine` among stable interfaces to define.
- **Evidence B:** `docs/SECURITY.md` §Execution safety: "The MVP should not execute arbitrary commands autonomously. Future execution adapters must: Distinguish read-only from mutating actions. Require explicit approval..." — places approval machinery in future adapters.
- **Why it blocks:** Determines whether an MVP interface stub for `PolicyEngine` is in scope or deferred, affecting FR-08/FR-09 interface freeze (Phase 2 decision gate).
- **Status:** **STOPPED — owner decision required.**

### C5 — Model provider support listed as a current Goal vs. explicitly later
- **Evidence A:** `README.md` §Goals ("Support optional local and external model providers through replaceable interfaces") with no milestone qualifier.
- **Evidence B:** `docs/PROJECT_VISION.md` §5 ("Context routing and model-provider integration come later"), `docs/ARCHITECTURE.md` §Interfaces ("`ModelAdapter` (later milestone)"), `docs/MVP_ROADMAP.md` Stage 4.
- **Why it blocks:** Not a functional contradiction if `README.md` §Goals is read as a long-term goal, but it misleads scope readers. Must be labelled as Stage 4 rather than MVP 0.1 in the approved scope statement; this report does not silently reclassify it.
- **Status:** **Documentation inconsistency — owner confirmation needed before scope freeze.**

### C6 — Task-contract completeness vs. governance rule (process conflict)
- **Evidence A:** `AGENTS.md` §Required task contract and `docs/ARENA_TASK_TEMPLATE.md` require Priority, Task owner, Created, Target milestone, Dependencies, Test commands, Risks, and Stop conditions, and state: "If any essential item is missing, ask one focused clarification and do not start implementation."
- **Evidence B:** `TASKS/TASK-001-requirements-map.md` supplies Agent, Status, Base, Allowed write path, Forbidden, Objective, Deliverables, Acceptance criteria, and V0 verification, but omits Priority, Task owner, Created, Target milestone, Dependencies, Test commands, Risks, and Stop conditions.
- **Impact on this task:** This is a documentation/discovery task (no implementation), so the analysis was completed without guessing the missing contract fields. No derived task contract was authored. For any subsequent **implementation** task, the missing fields must be completed by the owner before A3 starts.
- **Status:** **Flagged, not silently resolved.**

### C7 — Branch naming in task/playbook vs. active Arena session branch (process variance)
- **Evidence A:** `AGENTS.md` §Branch and write safety and `docs/ARENA_TEAM_PLAYBOOK.md` §4 require branch `agent/a1/task-001-requirements-map` from latest `main`. `TASKS/TASK-001-requirements-map.md` says "Base: latest `main`; work on a unique A1 branch" (no literal name).
- **Evidence B:** Active branch is `arena/907d5a0e-openagent-efficiency`, created from `715eec9d951e6480cb0d53ce3705d34dca9cf344` (= current `origin/main`).
- **Impact:** Base SHA is correct and branch is isolated, but the literal name deviates from the playbook convention. The branch name is fixed by the Arena session and cannot be renamed here; PR target is `main` and PR must not be merged by A1.
- **Status:** **Reported to owner; no silent change to branch/settings.**

---

## 5. Gaps — information absent from all repository documents

| ID | Gap | Exact source showing it is open | Blocks MVP (S1)? | Blocks later stages? |
|---|---|---|---|---|
| G1 | Implementation language/runtime, first supported host, storage format, plugin protocol, hook integration, exact API schema; Stage 0 checkbox "Confirm project requirements and supported first host" unchecked. | `docs/ARCHITECTURE.md` §Decisions still open; `docs/MVP_ROADMAP.md` Stage 0 | **YES** (coding cannot start) | YES |
| G2 | Concrete benchmark task definitions, baseline values, and predeclared correctness evaluation method; only 5 workload *categories* exist. | `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` §Workload categories | No (S1 logic can be built first) | **YES** (S3/V4 claims) |
| G3 | Retention and deletion policy, file permissions, storage format. | `docs/SECURITY.md` §Storage; `docs/ARCHITECTURE.md` §2 | **YES** (artifact store interface) | YES |
| G4 | Secret detection/redaction mechanism: what counts as a "likely secret", detection scope, and action on detection. | `docs/SECURITY.md` §Defaults; `docs/ARCHITECTURE.md` §1; `docs/MVP_ROADMAP.md` Stage 2 | **YES** (via C1) | YES |
| G5 | Artifact ID format and integrity hash algorithm ("stable identifiers and integrity hashes", "content hash"). | `docs/ARCHITECTURE.md` §1, §2; `docs/MVP_ROADMAP.md` Stage 1 | **YES** (store schema) | YES |
| G6 | Summary schema, range addressing format (byte offsets vs. line numbers), deterministic parser format list, and definition of "required" error signals/paths/line references. | `docs/ARCHITECTURE.md` §3, §4; `docs/PROJECT_VISION.md` §6.2; `docs/BENCHMARK_PLAN.md` §Quality safeguards | **YES** (summary interface + fixtures) | YES |
| G7 | Provider set, pricing source, and tokenizer identity needed for "actual monetary cost" and cache accounting. | `docs/BENCHMARK_PLAN.md` §Metrics, §Quality safeguards | No | **YES** (S3/S4) |
| G8 | Official Apache-2.0 text, NOTICE, third-party license inventory; `docs/REPOSITORY_AUDIT.md` table all "No / Pending". | `docs/LICENSE_REVIEW.md`; `docs/REPOSITORY_AUDIT.md` | No (discovery/internal docs) | **YES** (distribution/reuse) |
| G9 | Which "one integration with a real tool workflow" is targeted in Stage 2. | `docs/MVP_ROADMAP.md` Stage 2; `docs/FEATURE_MATRIX.md` §Evaluation rubric | No | **YES** (S2) |
| G10 | Ambiguity/failure taxonomy that triggers full retrieval fallback, and fallback record format. | `docs/PROJECT_VISION.md` §6.6; `docs/BENCHMARK_PLAN.md` §Quality safeguards | **YES** (FR-06 acceptance criterion) | YES |
| G11 | Verification level required for TASK-001's own report is V0, but no explicit list of "expected test commands" exists in the task contract; this report therefore uses read-only V0 commands only and claims no runtime tests. | `TASKS/TASK-001-requirements-map.md` §Verification; `AGENTS.md` §Required completion evidence | N/A (process) | N/A |

---

## 6. Unresolved decision register

`BLOCKS MVP` means the decision must be made before any implementation task can start. Options listed are only those present in the documents or the minimal alternatives implied by the stated conflict; this register does **not** choose one.

| ID | Decision to make | Origin | Options visible in documents | Impact / blocking |
|---|---|---|---|---|
| D1 | Resolve C1/C2: how are secret-bearing tool outputs handled relative to byte-for-byte original preservation? | `docs/ARCHITECTURE.md` §1–2, `docs/SECURITY.md` §Defaults/§Storage, `docs/PROJECT_VISION.md` §6.1 | Explicit local retention policy with full original (per `docs/SECURITY.md` §Defaults); capture-time secret avoidance/redaction (per `docs/ARCHITECTURE.md` §1); documented encoding guarantee for redacted originals (`docs/PROJECT_VISION.md` §6.1) | **BLOCKS MVP** (FR-01, FR-02, PS-02, NFR-02) |
| D2 | Declare exact MVP 0.1 stage set (C3): Stage 1 only, Stage 1+2, or Stages 1–3. | `README.md` §Initial MVP, `docs/PROJECT_VISION.md` §5, §6, `docs/MVP_ROADMAP.md` Stage 1–3 | Stage 1 core engine; Stage 1+CLI/integration; Stages 1–3 including benchmark quality gate | **BLOCKS MVP** (scope freeze, A3/A4 contracts) |
| D3 | Choose language/runtime and first supported host (Stage 0 exit gate). | `docs/ARCHITECTURE.md` §Decisions still open; `docs/MVP_ROADMAP.md` Stage 0 | Not specified — must follow repository and dependency audits (`docs/ARCHITECTURE.md`) | **BLOCKS MVP** |
| D4 | Choose storage format, retention/deletion policy, file permissions, artifact ID and hash scheme (G3, G5). | `docs/ARCHITECTURE.md` §2; `docs/SECURITY.md` §Storage; `docs/MVP_ROADMAP.md` Stage 1 | Not specified — "remain to be selected" | **BLOCKS MVP** |
| D5 | Define summary schema and range addressing (G6). | `docs/ARCHITECTURE.md` §4; `docs/PROJECT_VISION.md` §6.2 | Deterministic in MVP; model-based optional and later | **BLOCKS MVP** |
| D6 | Confirm deterministic parser format list for MVP (G6). | `docs/ARCHITECTURE.md` §3; `docs/MVP_ROADMAP.md` Stage 1 | Named examples: test reports, compiler diagnostics, JSON, diffs | **BLOCKS MVP** |
| D7 | Define ambiguity/failure taxonomy for full-retrieval fallback and fallback record format (G10). | `docs/PROJECT_VISION.md` §6.6; `docs/BENCHMARK_PLAN.md` §Quality safeguards | Full retrieval on ambiguity or missing evidence | **BLOCKS MVP** (FR-06) |
| D8 | Define secret detection/redaction mechanism (G4). | `docs/SECURITY.md` §Defaults; `docs/MVP_ROADMAP.md` Stage 2 | Not specified | **BLOCKS MVP** (PS-02) |
| D9 | Decide whether `PolicyEngine` is an MVP interface or future execution-adapter concern (C4). | `docs/ARCHITECTURE.md` §6, §Interfaces; `docs/SECURITY.md` §Execution safety | MVP core module vs. future adapters only | **BLOCKS Phase 2 interface freeze** |
| D10 | Confirm README §Goals model-provider item is Stage 4, not MVP 0.1 (C5). | `README.md` §Goals; `docs/PROJECT_VISION.md` §5; `docs/ARCHITECTURE.md` §Interfaces | Stage 4 per roadmap | **Blocks scope wording**, not S1 code |
| D11 | Freeze benchmark tasks, repetitions, environment, and predeclared correctness evaluation method (G2, G7). | `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` | 5 workload categories; baseline vs. optimized under identical conditions | **Blocks S3/V4 claims**, not S1 core |
| D12 | Select Stage 2 real-tool integration target and hook/API compatibility (G9). | `docs/MVP_ROADMAP.md` Stage 2; `docs/FEATURE_MATRIX.md` | Candidate leads unverified (`docs/REPOSITORY_AUDIT.md`) | **Blocks S2** |
| D13 | Complete Apache-2.0 license text, NOTICE, and third-party audit before distribution (G8, NFR-07). | `docs/LICENSE_REVIEW.md`; `docs/REPOSITORY_AUDIT.md` | Apache-2.0 provisional | **Blocks distribution/reuse**, not internal discovery |
| D14 | Complete missing fields in TASK-001..005 contracts (C6) before authorizing any implementation task. | `AGENTS.md` §Required task contract; `docs/ARENA_TASK_TEMPLATE.md` | Owner supplies Priority, Dependencies, Test commands, Risks, Stop conditions, etc. | **Blocks S1 implementation kickoff** (GOV-04) |
| D15 | Acknowledge branch-name variance (C7) and decide whether PR review proceeds from `arena/907d5a0e-openagent-efficiency`. | `docs/ARENA_TEAM_PLAYBOOK.md` §4; active git branch | Proceed from current isolated branch (base SHA correct) vs. recreate on `agent/a1/task-001-requirements-map` | Process decision; no product impact |

**Phase 2 decision gate order (from `docs/ARENA_TEAM_PLAYBOOK.md` §3):** A1 consolidates → A2, A4, A5 review relevant decisions → owner resolves D1–D15 and approves MVP scope → only then may A3 begin implementation.

---

## 7. Proposed dependency order for the first MVP tasks

This is a **proposed sequence**, not an approved task list or a modification of any task contract. It follows `docs/ARENA_TEAM_PLAYBOOK.md` §3 (Phase 1 parallel discovery → Phase 2 decision gate → Phase 3 bounded implementation) and `docs/MVP_ROADMAP.md` Stages 0–3. Exact task IDs, command lists, and file allowlists must be assigned by the owner using `docs/ARENA_TASK_TEMPLATE.md`.

### 7.1 Phase 1 (current, parallel, no code)

| Order | Task / owner | Depends on | Exclusive write path (from existing contracts) | Output needed by Phase 2 |
|---|---|---|---|---|
| 1 | TASK-001 / A1 (this report) | None | `reports/discovery/A1-requirements-map.md` | Requirements map, conflicts, decision register, dependency order |
| 1 | TASK-002 / A2 | None | `reports/discovery/A2-ecosystem-audit.md` | Verified candidate/license evidence for D3, D4, D13 |
| 1 | TASK-003 / A3 | None | `reports/discovery/A3-implementation-recon.md` | Actual environment/runtime/tooling facts for D3 |
| 1 | TASK-004 / A4 | TASK-001 requirements (conceptual only; no file dependency) | `reports/discovery/A4-test-strategy.md` | Test/fixture design and benchmark protocol inputs for D2, D6, D7, D11 |
| 1 | TASK-005 / A5 | None | `reports/discovery/A5-security-review.md` | Threat/retention/approval input for D1, D8, D9 |

### 7.2 Phase 2 (sequential decision gate)

1. Owner resolves D1–D15, especially **D2 (stage set)**, **D1/C1–C2 (secret vs. original)**, **D3/D4/D5/D6/D7/D8** (technical schema).
2. A1 records approved decisions in a separately assigned document (no file created here; outside TASK-001 allowlist).
3. A2/A4/A5 review only decisions relevant to their areas; owner approves MVP scope. **Hard gate: no implementation before this passes** (`docs/ARENA_TEAM_PLAYBOOK.md` §3, §8).

### 7.3 Phase 3–4 (proposed implementation dependency chain — blocked until Phase 2 passes)

| Step | Proposed bounded task | Requires | Exit gate / evidence |
|---|---|---|---|
| 3.1 | Artifact store + stable IDs + integrity hashes + retention/permissions | D1, D3, D4, D5 (range addressing), D14 | Originals recover correctly; corruption detected; no network (`docs/MVP_ROADMAP.md` Stage 1 exit gate) |
| 3.2 | Capture + metadata (exit code, timestamp, working dir, content hash) + secret policy | D1, D8, 3.1 | Capture acceptance; secret-policy tests |
| 3.3 | Deterministic parsers for approved formats | D6 | Stable structured output on declared formats; unknown text preserved |
| 3.4 | Structured reversible summary with source references + fallback on ambiguity | D5, D7, 3.1, 3.3 | Summary references resolve; exit codes/error signals/path/line references preserved; fallback recorded |
| 3.5 | Targeted retrieval (exact ranges / full artifact; ordering; missing/truncated signal) | D5, 3.1, 3.4 | Exact ordered slice; explicit missing/truncated indication |
| 3.6 | Unit tests for truncation, encoding, large output, corruption | 3.1–3.5 | Executed tests with observed `PASS`/`FAIL`/`BLOCKED` |
| 3.7 | (If D2 includes Stage 2) Minimal CLI, one approved real-tool integration, safe defaults, structured redacted logs | D2, D9, D12, 3.1–3.6 | Stage 2 deliverables exercised |
| 3.8 | (If D2 includes Stage 3) Baseline vs. optimized benchmark and quality gate | D2, D11, 3.7 | Reproducible raw results incl. negative/neutral; V4 only if measured |
| 4.1 | A5 independent review → A4 agreed tests → A3 defect fixes → owner merges | Each PR | `docs/ARENA_TEAM_PLAYBOOK.md` §3 Phase 4 |

**Notes on ordering:** Storage (3.1) precedes capture (3.2) because capture must emit IDs/hashes consistent with the store; parsers and summary (3.3–3.4) depend on the range-addressing scheme chosen in D5; retrieval (3.5) depends on both storage and summary addressing. Metrics (FR-10) and benchmark (FR-11) are decoupled from core logic for S1 but required before any cost claim (NFR-03, COST-01).

---

## 8. Explicit assumptions (labelled ASSUMPTION — not requirements)

- **ASSUMPTION-1:** "Original output" in `docs/PROJECT_VISION.md` §6.1 refers to the raw captured tool output bytes (not a redacted derivative), unless the owner resolves C1 differently. This is an interpretation of wording, not a decision.
- **ASSUMPTION-2:** `docs/MVP_ROADMAP.md` Stages 0–5 are sequential gates, so Stage 0 exit criteria must be satisfied before Stage 1 implementation. Grounded in the roadmap's stage numbering and "Exit gate" lines; the owner has not reordered them.
- **ASSUMPTION-3:** The phrase "first host" in `docs/MVP_ROADMAP.md` Stage 0 will be a developer computer (CLI), consistent with `docs/ARCHITECTURE.md` §Platform strategy ("Start with a portable core and CLI on a developer computer"). Android is explicitly later.
- **ASSUMPTION-4:** `docs/FEATURE_MATRIX.md` is a hypothesis register, not an approved feature list, because its own header says "Initial hypotheses; verify each item against source code before implementation."
- **ASSUMPTION-5:** `docs/ARCHITECTURE.md` status "Draft ... boundaries to validate" means its module split is proposed, not frozen; FR-01–FR-09 trace to it as *documented intent*, pending the Phase 2 decision gate.
- **ASSUMPTION-6:** "Passing V0" for TASK-001 means link/consistency/traceability verification of Markdown documents only; no software build, test suite, or benchmark is implied or claimed.
- **ASSUMPTION-7:** The five `TASKS/TASK-00*.md` files represent exclusive file ownership for Phase 1; this report does not edit any of them.
- **ASSUMPTION-8:** Base commit `715eec9d951e6480cb0d53ce3705d34dca9cf344` equals current `origin/main`; any later merge to `main` by another agent would require re-checking traceability before acceptance.

---

## 9. What this report deliberately does NOT do

- Does not resolve C1–C7 or choose options in D1–D15.
- Does not define a language, storage format, hash algorithm, summary schema, API signature, secret-detection rule, retention period, benchmark task, or numeric savings target (G1–G10).
- Does not author any task contract, implementation plan with approved file allowlists, or product code.
- Does not modify any file other than this report.
- Does not claim any test, build, benchmark, or security assurance was executed.

---

## 10. V0 verification evidence

### 10.1 Exact commands run (all read-only; working directory `/home/user/OpenAgent-Efficiency`)

| Command | Purpose | Exit code |
|---|---|---|
| `git status --short --branch` | Confirm active branch and clean tree | 0 |
| `git branch -a` | Confirm branch isolation | 0 |
| `git log --oneline -8` | Inspect base commit | 0 |
| `find . -path ./.git -prune -o -type f -print \| sort` | Full file inventory (19 files) | 0 |
| `git remote -v` | Confirm `origin` URL | 0 |
| `git fetch origin main` | Verify latest base SHA | 0 |
| `git rev-parse HEAD origin/main` | Confirm HEAD == `origin/main` == `715eec9...` | 0 |
| `gh pr list --state all --limit 20` | Confirm only PR #1 merged; no open conflicting PRs | 0 |
| `python3 --version` | Environment version: Python 3.11.2 | 0 |
| `git --version` | Environment version: git 2.39.5 | 0 |
| Inline Python Markdown relative-link checker over the 19 pre-existing `.md` files | 10 relative links checked, 0 broken | 0 |
| Same relative-link checker re-run after adding this report (20 `.md` files) | 11 relative links checked, 0 broken | 0 |
| `wc -l -c reports/discovery/A1-requirements-map.md` | 343 lines, 54331 bytes | 0 |

### 10.2 Results and limitations

- **V0 — PASS (documentation/traceability):** all 19 pre-existing files read; all relative Markdown links resolve (10 before, 11 after this report; 0 broken); every requirement ID in §2 maps to a concrete source path and section in §3; no inaccessible files.
- **V1, V2, V3, V4 — NOT RUN:** no source code, test infrastructure, build system, or benchmark exists in this repository; TASK-001 specifies V0 only. Per `docs/ARENA_TEAM_PLAYBOOK.md` §6, V0 does not imply any higher level.
- **Inconsistencies found:** C1–C7 (§4); **gaps found:** G1–G11 (§5); **decisions required:** D1–D15 (§6).
- **Path scope and secret hygiene:** only `reports/discovery/A1-requirements-map.md` was created; no product source code, other reports, `main`, workflows, settings, or secrets were changed; no credentials or private data appear in this report.

---

## 11. Identifier reconciliation addendum — A1↔A3 U-IDs (origin: FOLLOWUP-02; reconciled: FOLLOWUP-04)

- **Added:** 2027-01-02, on branch `arena/080dbb56-openagent-efficiency` at base `df807302bd5c8d0104ca761411e1225925765461`. Sections 1–10 above are this report's original analysis and are unchanged; this addendum is **additive only**.
- **Trigger:** `AF-02` (BLOCKER) in [docs/ISSUES_SOLUTIONS.md](../../docs/ISSUES_SOLUTIONS.md) — "U-01..U-15 of A1 collide with U-01..U-10 of A3", raised by A5 in PR #6.
- **Canonical rule (binding):** the fifteen gates in [docs/MVP_FOUNDATION_SPEC.md](../../docs/MVP_FOUNDATION_SPEC.md) §8 stay canonical; A3's ten items are cited as `A3-U-nn`. The rule itself is specified there in §8.1.1 (R1–R6). This addendum does not restate or alter it — it maps the same A3 items onto **this report's** registers (D/G and FR/NFR/PS), because this report is the one that owns D1–D15 and G1–G11.
- **Status of every item below:** recorded, not resolved. No decision, gap, requirement or gate is closed, promoted or renumbered here.

### 11.1 The colliding registers

| Register | Owning file | Series | Meaning | Collision |
|---|---|---|---|---|
| Canonical deferred gates | [docs/MVP_FOUNDATION_SPEC.md](../../docs/MVP_FOUNDATION_SPEC.md) §8 | `U-01..U-15` | Stage 1 implementation gates deferred by OD §3 | collides with A3 architecture |
| Requirement/test matrix | [docs/REQUIREMENTS_TRACEABILITY.md](../../docs/REQUIREMENTS_TRACEABILITY.md) §2–§3, §7 | `REQ-01..38`, `T-01..38`, `CF-01..06` | requirements, future tests, supersessions | no collision observed |
| Decisions / gaps / conflicts (this report) | `reports/discovery/A1-requirements-map.md` | `D1..D15`, `G1..G11`, `C1..C7` | pre-OD decision register | collides with A3 recon |
| A3 architecture gates | `reports/foundation/A3-rust-architecture.md` (PR #4) §2.3 | `U-01..U-10` | deferred implementation items | collides with canonical gates |
| A3 recon blockers/decisions | `reports/discovery/A3-implementation-recon.md` (PR #4) | `B1..B9`, `D1..D10` | readiness blockers and decisions | `D1..D10` collides with this report's `D1..D15` |

The `D`-series collision is recorded and **deliberately not mapped item-by-item** here: [docs/REQUIREMENTS_TRACEABILITY.md](../../docs/REQUIREMENTS_TRACEABILITY.md) §5 already classifies A3's `B1–B9` and `D1–D10` as "**not** approved requirements", and a partial mapping of two differently-scoped lists would manufacture equivalences that do not exist. The rule instead is: an unqualified `D-nn`/`G-nn` in an A1 document means this report; A3 recon items are cited as `A3-D-nn` / `A3-B-nn`.

### 11.2 A3 gates → canonical gate → this report's decision/gap registers

Relation labels follow the definitions in [MVP_FOUNDATION_SPEC.md](../../docs/MVP_FOUNDATION_SPEC.md) §8.1.1: EQUIVALENT (same scope both ways), SUBSET (A3 is narrower), PARTIAL (overlap only), SPLIT (one A3 item decomposes across multiple A1 gates), RELATED (thematic relation only), and NONE (no mapping). These are mapping dispositions, not decisions or gate closures. `GAP` is a coverage-gap marker, not a relation; `NEW SUB-QUESTION` marks a derived, unratified question that is not a canonical gate or approved requirement.

| A3 ID | Canonical A1 gate(s) | This report's decision | This report's gap | Affected FR/NFR/PS | Relation | Confidence |
|---|---|---|---|---|---|---|
| `A3-U-01` | `U-04` | D1 (pre-OD framing only — the vault is one resolution path for C1/C2; OD-02 (C) now governs, see `CF-01`) | — | FR-02, NFR-02, PS-02, PS-06 | SUBSET | HIGH |
| `A3-U-02` | `U-02` (partial) + `U-03` (opt-in scope only) | D8 | G4 | FR-01, PS-02, PS-07, NFR-08 | PARTIAL across two gates; neither gate is fully covered | MEDIUM |
| `A3-U-03` | `U-08`, `U-06`, `U-07` (range limits only), `U-12` | D4 | G3 | FR-02, NFR-08, PS-06, PS-07 | SPLIT (one A3 item decomposed across four canonical A1 gates) | MEDIUM |
| `A3-U-04` | `U-05` | D6 | G6 | FR-03, NFR-08, PS-05 | SUBSET | HIGH |
| `A3-U-05` | `U-07` | D5, D7 | G6, G10 | FR-04, FR-06, NFR-02, UX-03 | SUBSET | HIGH |
| `A3-U-06` | `U-09` | D3 (part) | G1 | FR-07, PS-07, UX-02 | SUBSET | HIGH |
| `A3-U-07` | `U-07.a` (no gate) | **none** — raised after this report existed | **none** | FR-04, NFR-02 | NEW SUB-QUESTION | HIGH |
| `A3-U-08` | `U-11` (`U-11.a`) | D8 (metadata-scope half only) | G4 (metadata-scope half only) | FR-01, PS-02, PS-06 | PARTIAL: timestamp half is new | MEDIUM |
| `A3-U-09` | `U-10` (primary); `U-13` (A3 §8/§9 test-command cross-reference only) | D3 | G1, G8 | FR-08, NFR-05, NFR-07 | SUBSET of `U-10`; `U-13` is cross-reference only | HIGH |
| `A3-U-10` | `U-09` | D3 (part) | G1 | FR-07, UX-02, NFR-06 | SUBSET | HIGH |

**OD-02 limitation traceability:** A3-U-02's mandatory statement that secret detection/redaction is imperfect is covered by canonical gate U-02's false-positive/false-negative policy. In the requirements matrix this flows to REQ-10 and test T-10; the separate opt-in aspect maps only partially to U-03/REQ-12/T-12. This mapping does not imply perfect detection or close either gate.\n\n**Method and limits of §11.2.** Each row was checked against A3 §2.3 and the canonical gate wording in spec §8. A relation label describes scope only; it does not approve or close a gate. `A3-U-09`'s U-13 reference is limited to A3's test-command mentions in §8/§9 and is not its primary mapping. Confidence records the strength of the textual mapping judgement, not owner approval.

### 11.3 Cross-reference to decisions already closed elsewhere (not re-opened here)

Five of this report's D-items were overtaken by later owner decisions. This addendum only **points at** the existing record; it does not re-decide and does not close them by its own authority.

| This report's decision | Recorded supersession (cross-reference only) |
|---|---|
| D1 (secret-bearing output vs byte-for-byte original) | OD-02 (C) — recorded as `CF-01` in the traceability matrix |
| D2 (exact MVP 0.1 stage set) | OD-01 — Stage 1 only |
| D3 (language/runtime and first host) | OD-03 — Rust, standalone local CLI, Linux first; dependency identity still gated by `U-10` |
| D4 (storage format, retention, permissions, IDs, hash) | OD-04 for store and hash scope (`CF-04`); retention values and permission bits remain open under `U-08` |
| D9 (`PolicyEngine` in MVP vs future adapters) | OD-05 (A) — recorded as `CF-02` |

D5, D6, D7, D8, D10–D15 are **not** closed by OD and remain exactly as written in §6.

### 11.4 What this addendum does not do

- Does not modify [docs/MVP_FOUNDATION_SPEC.md](../../docs/MVP_FOUNDATION_SPEC.md)'s gate content, [docs/REQUIREMENTS_TRACEABILITY.md](../../docs/REQUIREMENTS_TRACEABILITY.md)'s REQ/T rows, [docs/OWNER-DECISIONS.md](../../docs/OWNER-DECISIONS.md), A3's two reports, or [docs/ISSUES_SOLUTIONS.md](../../docs/ISSUES_SOLUTIONS.md).
- Does not close `AF-02`; that register is owned by a separate task and must not be self-certified by A1.
- Does not resolve C1–C7, D1–D15 or G1–G11, and does not convert A3's proposals (byte-offset default, stdin-only first slice, recompute-over-persist) into decisions.
- Does not claim any test, build or benchmark; V0 only, per §10 and §11.5.

### 11.5 V0 checks for this addendum

The historical checks for TASK-001-FOLLOWUP-02 are recorded in [docs/MVP_FOUNDATION_SPEC.md](../../docs/MVP_FOUNDATION_SPEC.md) §12.3. The focused correction evidence for TASK-001-FOLLOWUP-04, including the checks actually rerun and their limits, is recorded in §12.4. The current correction does not claim a repository-wide link check or a full V0 pass.
