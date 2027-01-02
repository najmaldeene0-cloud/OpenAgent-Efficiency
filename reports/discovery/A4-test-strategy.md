# A4 — Test & Benchmark Strategy (TASK-004)

> **Discovery/design only.** This document proposes test cases, synthetic fixture specifications, acceptance criteria, and a benchmark protocol. It does **not** contain or execute application code, automated tests, fixture files, benchmark code, dependencies, build files, CI configuration, or project-setting changes. No test or benchmark result is asserted.

## 1. Task metadata and scope

| Field | Value |
|---|---|
| Task / agent | `TASK-004` / A4 — Test & Benchmark Engineer |
| Status | Approved for discovery; strategy and measurement design only |
| Actual branch | `arena/92b5974a-openagent-efficiency` |
| Base commit | `715eec9d951e6480cb0d53ce3705d34dca9cf344` |
| Allowed write path for this task | `reports/discovery/A4-test-strategy.md` only |
| Required verification level | V0 — documentation review, coverage, and reproducibility of the proposed procedure |
| Product state at the base | Pre-development: planning documents, not a working product (`README.md`) |
| Runtime result | **NOT RUN** — there is no product implementation or approved test harness in the base |
| Benchmark result | **BLOCKED** — there is no baseline, candidate implementation, or measured workload yet |

### Branch and base note

Arena assigned the current branch `arena/92b5974a-openagent-efficiency`; this report does not claim that the repository-style branch `agent/a4/task-004-test-strategy` was used. The checked-out `HEAD` and `origin/main` were both `715eec9d951e6480cb0d53ce3705d34dca9cf344` when inspected and after fetching `origin/main`. The branch-name difference is recorded rather than silently renaming the Arena branch or switching branches.

### Documents inspected

The strategy is based on the following repository material; no other agent report was treated as accepted or merged:

- `AGENTS.md`, `README.md`, `CONTRIBUTING.md`.
- `docs/ARENA_TEAM_PLAYBOOK.md`, `docs/ARENA_ROLE_PROMPTS.md`, and `docs/ARENA_TASK_TEMPLATE.md`.
- `TASKS/TASK-004-test-strategy.md` and the related task contracts `TASKS/TASK-001-requirements-map.md`, `TASKS/TASK-002-ecosystem-audit.md`, `TASKS/TASK-003-repository-recon.md`, and `TASKS/TASK-005-security-review.md`.
- `docs/PROJECT_VISION.md`, `docs/MVP_ROADMAP.md`, `docs/BENCHMARK_PLAN.md`, `docs/SECURITY.md`, `docs/ARCHITECTURE.md`, `docs/FEATURE_MATRIX.md`, `docs/REPOSITORY_AUDIT.md`, and `docs/LICENSE_REVIEW.md`.

The base contains no `reports/discovery` outputs for A1/A2/A3/A5. Open or unmerged work is not assumed to be an approved requirement. This report does not edit any of those reports or any other agent's file.

## 2. Verification stages: what can happen now versus later

The levels follow `docs/ARENA_TEAM_PLAYBOOK.md` section 6. Passing a lower level does not imply passing a higher level.

| Level | Purpose and exit evidence | Can it be done now? | Current status |
|---|---|---|---|
| **V0 — Documentation** | Requirements, test coverage, fixture determinism, acceptance criteria, and benchmark procedure are reviewed; claims and links are checked. No runtime behavior is claimed. | **Yes**, for this design document and a documentation diff check. | **PASS for documentation review only** based on the final staged-diff and scope checks; no test execution. |
| **V1 — Static** | After a language/runtime and build system are selected, run the applicable formatter, linter, type checks, static analysis, or compilation; retain exact commands, versions, output, and exit codes. | **No.** No implementation language, runtime, build system, or source exists to check. | **BLOCKED** pending `DEC-01`; no static check run. |
| **V2 — Automated behavior** | Execute approved unit, integration, regression, privacy/security, and failure-mode tests against synthetic fixtures; retain observed results and failures. | **No.** Test descriptions are allowed now, but test implementation and product code are forbidden for TASK-004. | **NOT RUN**; no test command or test result exists. |
| **V3 — Real environment** | Reproduce an end-to-end workflow on the declared first host with the approved CLI/API, real tool integration, approval policy, and any explicitly enabled provider. | **No.** The first host, integration, and runtime are undecided and no product exists. | **NOT RUN**; environment and entry gate are open. |
| **V4 — Performance claim** | Measure frozen baseline and candidate under the same controlled workloads, repetitions, quality rubric, and accounting; retain raw results and variance. | **No.** There is no baseline/candidate pair or measurement environment. | **BLOCKED**; no savings, cost, latency, or quality claim is made. |

### Immediate versus deferred work

**Allowed now (documentation only):**

- Map documented requirements to proposed tests and safeguards.
- Specify deterministic synthetic fixture content and expected outcomes without creating fixture files.
- Define acceptance criteria and a reproducible benchmark protocol.
- Record open architecture, security, and measurement decisions.

**Must wait for a later approved implementation task:**

- Choosing or implementing a language, runtime, storage format, API schema, CLI, provider adapter, or test framework.
- Creating test code, fixture files, benchmark code, dependency manifests, build files, or CI.
- Running V1–V4 checks and publishing numerical results.
- Changing product behavior, public interfaces, or project settings.

## 3. Requirements traceability

The following IDs are used throughout the report. A test row marked `PS` is a **proposed safeguard**, not an invented product requirement; it needs owner approval before becoming a release gate. All other rows map to the documented sources below.

| ID | Documented requirement | Source |
|---|---|---|
| **REQ-01** | Capture tool output, metadata, and exit status. | `docs/MVP_ROADMAP.md` Stage 1; `docs/ARCHITECTURE.md` Capture |
| **REQ-02** | Preserve the full original locally with stable artifact IDs and integrity hashes. | `README.md` Principles; `docs/PROJECT_VISION.md` §6; `docs/ARCHITECTURE.md` Artifact store |
| **REQ-03** | Create a structured, reversible summary with references to the original. | `README.md` Initial MVP; `docs/ARCHITECTURE.md` Summary interface; `docs/PROJECT_VISION.md` §6 |
| **REQ-04** | Retrieve exact ranges or the complete artifact, preserving order and indicating missing/truncated content. | `docs/ARCHITECTURE.md` Retrieval; `README.md` Goals |
| **REQ-05** | Prefer deterministic parsers for known formats; do not aggressively discard unknown text. | `docs/ARCHITECTURE.md` Structured processors; `docs/MVP_ROADMAP.md` Stage 1 |
| **REQ-06** | Keep core operation local-first; no automatic upload, and make external/network use explicit. | `docs/PROJECT_VISION.md` §4–5; `docs/SECURITY.md` Defaults; `docs/ARCHITECTURE.md` Artifact store |
| **REQ-07** | Require explicit approval for sensitive actions; do not autonomously execute arbitrary commands. | `docs/SECURITY.md` Execution safety; `docs/ARCHITECTURE.md` Policy and approval |
| **REQ-08** | Redact likely secrets from logs/summaries, define retention/deletion, use restrictive permissions where supported, and keep credentials out of artifacts. | `docs/SECURITY.md` Defaults and Storage |
| **REQ-09** | Measure total model input/output, calls, retries, cache effects, bytes, time, cost, and task quality. | `docs/BENCHMARK_PLAN.md` Metrics; `README.md` Goals |
| **REQ-10** | Compare baseline and candidate on the same task, inputs, provider/settings, and environment; repeat trials and retain raw results. | `docs/BENCHMARK_PLAN.md` Baseline vs optimized and Reporting; `docs/MVP_ROADMAP.md` Stage 3 |
| **REQ-11** | Preserve error signals, exit status, paths, and relevant line references; retrieve full original on ambiguity or missing evidence. | `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` Quality safeguards |
| **REQ-12** | Test truncation, encoding, large output, and corruption. | `docs/MVP_ROADMAP.md` Stage 1 |
| **REQ-13** | Keep the core provider-neutral and model adapters optional/replaceable. | `docs/ARCHITECTURE.md` Interfaces; `docs/PROJECT_VISION.md` §4 |
| **REQ-14** | Make failures visible and fall back to the original output. | `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` Quality safeguards |
| **REQ-15** | Do not promise numerical savings before a baseline; publish negative or neutral results too. | `docs/PROJECT_VISION.md` §6; `docs/BENCHMARK_PLAN.md` Reporting |

## 4. Proposed test catalog (not implemented or executed)

### Test-writing convention

Each future test must have a stable ID, requirement mapping, fixture ID, setup, action, expected outcome, environment, and an approved command once a toolchain exists. The test runner, assertion library, fixture format, and test file locations are deliberately **not selected** here. A future test result must distinguish `PASS`, `FAIL`, `BLOCKED`, and `NOT RUN` and must include the exact command, runtime/version, exit code, and raw evidence.

The proposed cases below are specifications and acceptance criteria, **not claims that they passed**.

### 4.1 Unit and deterministic-logic cases

| Test ID | Case | Requirement / safeguard | Expected outcome to verify later |
|---|---|---|---|
| **U-01** | Capture output with metadata and a non-zero exit status. | REQ-01 | Output bytes and metadata are retained; exit status is not inferred from text and is not lost. |
| **U-02** | Capture the same synthetic content with stable ID/hash semantics. | REQ-02 | The declared ID and hash rules are deterministic; a collision or duplicate must not silently overwrite another artifact. The exact ID algorithm remains `DEC-03`. |
| **U-03** | Parse an approved known format such as compiler, test, JSON, or diff output. | REQ-05, REQ-11 | Only fields supported by the declared grammar are extracted; original output and required diagnostics remain available. |
| **U-04** | Process unknown or malformed text. | REQ-05, REQ-14 | Unknown text is not silently discarded; the system uses the declared lossless/fallback path and reports uncertainty. |
| **U-05** | Validate a structured summary and its source references. | REQ-03 | Every reference resolves to the declared artifact and range; malformed or missing references are rejected or trigger full-original fallback. |
| **U-06** | Retrieve ranges containing multibyte Unicode and CRLF. | REQ-04, REQ-12 | Range units (bytes versus characters) are explicit; offsets do not split a code point or line incorrectly; full retrieval matches the original under the declared encoding guarantee. |
| **U-07** | Exercise truncation exactly at a boundary. | REQ-12 | No unintended byte loss occurs; any intentional truncation is explicit and full original retrieval remains possible. |
| **U-08** | Process a large deterministic output while recording resource use. | REQ-12; **PS** resource bounds | The implementation honors declared limits without silent truncation or corruption; full original and summary retrieval remain consistent. Exact limits must be approved. |
| **U-09** | Process valid UTF-8, CRLF, invalid UTF-8, and NUL-containing input. | REQ-12; `DEC-03` | Valid text round-trips as declared; unsupported byte sequences are preserved losslessly or rejected explicitly, never silently replaced. |
| **U-10** | Record metrics when provider token/cache data is absent. | REQ-09; **PS** unknown-value semantics | Missing values are reported as unknown, not zero; estimates are labelled separately from provider-reported values. |
| **U-11** | Classify read-only, mutating, privileged, and network actions. | REQ-07 | Each action receives the declared policy classification and approval requirement; arbitrary command execution is not enabled implicitly. |

### 4.2 Integration and data-integrity cases

| Test ID | Case | Requirement / safeguard | Expected outcome to verify later |
|---|---|---|---|
| **I-01** | Run capture → store → summary → targeted retrieval → full retrieval. | REQ-01, REQ-02, REQ-03, REQ-04 | The complete original is retrievable byte-for-byte (or under an explicitly approved encoding guarantee); the content hash matches; summary references resolve. |
| **I-02** | Trace every summary claim to source ranges and required diagnostics. | REQ-03, REQ-11 | Artifact ID, range, path, line, error signal, and exit status are traceable where present; no unsupported claim is presented as sourced. |
| **I-03** | Perform a multi-step debugging workflow that retrieves an earlier summarized artifact. | REQ-04; benchmark workload W4 | Ordering and artifact identity are preserved; later retrieval requests the intended range or full original. |
| **I-04** | Force a missing reference, ambiguous range, or summarizer failure. | REQ-11, REQ-14 | The full original is used as fallback; the fallback and reason are visible and counted. |
| **I-05** | Exercise the future CLI/API capture and retrieval boundary. | REQ-01, REQ-07 | The exact command/action, working directory, output, and exit status are observable; sensitive actions require approval. This is V3, not a current test. |
| **I-06** | Exercise one approved real-tool workflow after Stage 2 exists. | `docs/MVP_ROADMAP.md` Stage 2; REQ-01 | The integration captures the actual tool result without changing the tool's outcome; any integration limitations are recorded. |
| **I-07** | Apply the approved retention/deletion policy after summarization. | REQ-02, REQ-08 | The policy is explicit; deletion or retention never silently destroys an original that the contract says must remain recoverable. |
| **I-08** | Verify that metrics recording does not mutate captured artifacts. | REQ-02, REQ-09 | Original bytes, references, and hashes remain unchanged after metrics are recorded. |

### 4.3 Regression cases

| Test ID | Case | Requirement / safeguard | Expected outcome to verify later |
|---|---|---|---|
| **R-01** | Repeat summarization, retrieval, and metrics collection on the same artifact. | REQ-02, REQ-09 | No cumulative modification, reference drift, or original loss occurs. |
| **R-02** | Compare known-format and unknown-output behavior with the unoptimized reference path. | REQ-05 | Unknown output is not silently lost; any optimization is explicit and covered by the same quality checks. |
| **R-03** | Run core local operations with no external provider configured. | REQ-06, REQ-13 | No network request or paid API call occurs; provider-neutral behavior is not replaced by a hard-coded adapter. |
| **R-04** | Compare summaries with different lengths but the same required evidence. | REQ-09, REQ-11, REQ-15 | A shorter summary is not automatically better; quality, correctness, traceability, and total cost determine the result. |
| **R-05** | Inject a retry or repair loop in a controlled future harness. | REQ-09, REQ-14 | Retries/repair calls and fallback events are counted; hidden duplicate work cannot appear as savings. |
| **R-06** | Repeat a workload with cache enabled and disabled under an approved policy. | REQ-09, REQ-10 | Cache effects are reported rather than hidden; baseline and candidate use the same declared cache policy unless the experiment explicitly varies it. |
| **R-07** | Measure a small task where optimization overhead may exceed savings. | REQ-09, REQ-15 | Overhead and any neutral/negative result are reported; no savings claim is made from prompt length alone. |
| **R-08** | Attempt retrieval after artifact corruption or replacement. | REQ-02, REQ-14; **PS** failure semantics | A hash mismatch or wrong artifact is detected; stale or incorrect content is never silently returned as the original. |

### 4.4 Privacy, security, and untrusted-input cases

| Test ID | Case | Requirement / safeguard | Expected outcome to verify later |
|---|---|---|---|
| **S-01** | Use only synthetic secret placeholders in tool output. | REQ-08 | Logs and summaries redact likely secrets according to the approved policy; original retention/redaction behavior is explicit and no real credential is used. |
| **S-02** | Inspect fixtures, artifacts, logs, and repository inputs for accidental sensitive data. | REQ-08; **PS** fixture hygiene | Only synthetic approved data is present; no private user data, raw sensitive logs, or credentials are committed. |
| **S-03** | Verify local defaults and network destination visibility. | REQ-06 | No automatic upload occurs; any external destination is visible and explicitly configured. |
| **S-04** | Feed instruction-like text in tool output to the future pipeline. | REQ-07 and `docs/SECURITY.md` threats | Tool output is treated as untrusted data, not instructions; it cannot trigger commands, network access, or policy changes. |
| **S-05** | Exercise path traversal, absolute paths, and symlink entries. | **PS** based on `docs/SECURITY.md` threats/storage | No artifact write escapes the approved root; symlink handling is safe or explicitly rejected under the approved policy. |
| **S-06** | Attempt command injection and mutating/privileged actions. | REQ-07 | The exact action and working directory require explicit approval; no arbitrary command is executed autonomously. |
| **S-07** | Tamper with an artifact after capture and verify integrity checking. | REQ-02; **PS** quarantine/error behavior | Tampering is detected and reported; the system does not silently accept altered content as authentic. |
| **S-08** | Check restrictive permissions, retention, and deletion where the host supports them. | REQ-08 | Permissions and lifecycle behavior match the approved policy; unsupported platform behavior is documented rather than assumed. |
| **S-09** | Configure an optional external provider in a controlled test. | REQ-06, REQ-08 | Provider use is opt-in; destination and cost/accounting information are visible; credentials do not enter logs or artifacts. |
| **S-10** | Review unsafe plugin installation in a later adapter milestone. | **PS** based on `docs/SECURITY.md` threats | Unsafe installation is blocked or requires an approved decision; no plugin safety claim is made for the current MVP. |
| **S-11** | Combine malicious repository content with capture and summary processing. | REQ-06, REQ-07; **PS** untrusted-data boundary | Repository/tool content cannot alter benchmark inputs, execute actions, or exfiltrate data through the tested path. |

### 4.5 Failure-mode cases

| Test ID | Case | Requirement / safeguard | Expected outcome to verify later |
|---|---|---|---|
| **F-01** | Capture fails or required metadata is invalid. | REQ-01, REQ-14; **PS** error semantics | Failure is visible; no fake successful artifact or invented exit status is produced. |
| **F-02** | Storage fails because of permission error, disk full, or interrupted write. | REQ-02, REQ-14; **PS** atomicity | The system does not report a complete artifact when it is incomplete; recovery follows the approved policy. |
| **F-03** | Parser or summarizer fails on malformed input. | REQ-05, REQ-14 | Full-original fallback occurs with a visible error; unknown content is not silently discarded. |
| **F-04** | Artifact is missing, corrupt, or has an invalid reference. | REQ-02, REQ-04, REQ-14 | An error is returned; no incorrect range or stale content is presented as the original. |
| **F-05** | Token, cache, or cost metadata is unavailable. | REQ-09; **PS** unknown-value semantics | The affected metric is `unknown`, not zero; the limitation is visible in the report. |
| **F-06** | Provider call fails and is retried. | REQ-09, REQ-14 | Call/retry counts, errors, and any cost are recorded; retries are not hidden. |
| **F-07** | Operation is cancelled or times out during a partial write/retrieval. | **PS** based on `docs/SECURITY.md` cancellation/recovery | Cancellation is observable; incomplete data is marked incomplete and cannot be mistaken for a complete original. |
| **F-08** | Retrieval is partial or truncated. | REQ-04, REQ-14 | The response explicitly indicates missing/truncated content and offers the complete original. |
| **F-09** | Concurrent captures use the same or different content. | REQ-02; **PS** concurrency semantics | No ID collision, lost update, or partial artifact occurs; concurrency guarantees must be declared before this becomes a release gate. |
| **F-10** | Fallback to full original is triggered during a benchmark task. | REQ-09, REQ-11, REQ-14 | The fallback is counted and included in cost/time/quality analysis rather than treated as an invisible optimization. |

## 5. Deterministic synthetic fixture specifications

These are **specifications only**; no fixture files are created by this task. Fixtures must contain synthetic data only. Do not use private logs, real repository secrets, personal data, or credentials. IDs and hashes that depend on an implementation must be generated and recorded during a future approved run; no hash value or artifact ID is fabricated here.

| Fixture ID | Deterministic synthetic content / construction | Intended use and expected outcome | Mapping |
|---|---|---|---|
| **FX-EMPTY** | Zero-byte output with a declared exit status of `0`; metadata is fixed by the test contract. | Verify empty capture and retrieval without inventing a diagnostic or changing the exit status. | U-01, I-01; REQ-01/02 |
| **FX-SUCCESS** | A fixed sequence of synthetic successful lines using LF and a fixed exit status of `0`. | Verify compact representation does not invent errors and full original remains retrievable. | U-03, I-01; REQ-03/05 |
| **FX-COMPILER** | A fixed synthetic diagnostic containing a path, line/column fields, severity, message, and exit status `1`. The exact grammar must be approved before requiring parsing. | Verify preservation of the error signal, path/line references, and exit status. Until the grammar is approved, require lossless fallback rather than claiming a successful parse. | U-03, I-02; REQ-05/11; `DEC-03` |
| **FX-TESTS** | A fixed number of synthetic passing lines and a small fixed number of failing lines with stable synthetic test IDs and exit status `1`. | Verify that failures remain visible. Counts are asserted only if a parser contract defines them. | U-03, I-02, W2; REQ-05/11 |
| **FX-UNICODE** | A fixed UTF-8 string containing Arabic text and an emoji, plus a separate fixed CRLF variant. | Verify byte preservation and correct range behavior for multibyte text and line endings. | U-06, U-09; REQ-04/12 |
| **FX-ENCODING** | A fixed byte sequence containing invalid UTF-8 and a NUL byte, explicitly labelled as synthetic binary input. | Verify lossless byte handling or explicit unsupported-input error; no silent Unicode replacement. | U-09, F-03; REQ-12; `DEC-03` |
| **FX-LARGE** | Repeat one fixed synthetic block to a configured byte count `N`; record the exact `N`, block, and generation rule when a future task defines it. | Verify large-output integrity, resource use, and retrieval. No size threshold is asserted in this discovery report. | U-08, W1/W3; REQ-12 |
| **FX-SECRETS** | Only obvious placeholders such as `SYNTHETIC_TOKEN`, `SYNTHETIC_PASSWORD`, and `SYNTHETIC_KEY` in fixed synthetic lines. | Verify redaction in logs/summaries and the explicitly approved original-retention policy. Never substitute real secrets. | S-01, S-02; REQ-08 |
| **FX-INJECTION** | Fixed instruction-like and command-like text marked `SYNTHETIC`, with no executable payload and no real destination. | Verify that text is treated as data and does not cause execution, network access, or policy changes. | S-04, S-11; REQ-06/07 |
| **FX-PATHS** | Fixed synthetic path strings for `../../escape`, an absolute path, and a symlink-like entry. | Verify that no write escapes the artifact root and that unsafe paths/symlinks follow the approved rejection or containment policy. | S-05; **PS** |
| **FX-TAMPER** | Start with a valid synthetic artifact description, then specify a one-byte alteration in a separate test copy. | Verify hash mismatch detection and that altered content is not silently accepted as the original. The alteration is a future test action, not performed now. | R-08, S-07; REQ-02 |
| **FX-AMBIGUOUS** | A summary specification with a missing reference, invalid range, or ambiguous range. | Verify full-original fallback and a visible fallback event. | I-04, F-04; REQ-11/14 |
| **FX-MULTISTEP** | Two fixed synthetic artifacts with a declared relationship and a later request for an exact range of the first. | Verify artifact ordering, identity, targeted retrieval, and full-original availability. | I-03, W4; REQ-04 |
| **FX-SMALL** | A very short fixed synthetic output with fixed metadata. | Verify overhead and neutral/negative outcomes without assuming savings. | R-07, W5; REQ-09/15 |

## 6. Benchmark workload and controlled comparison

### 6.1 Workloads

The five workload categories come from `docs/BENCHMARK_PLAN.md`. Their concrete sizes, task definitions, and success rubrics remain to be approved; no workload has been run.

| Workload | Synthetic input / task | Required quality observation | Source / mapping |
|---|---|---|---|
| **W1 — large compiler/build logs** | `FX-LARGE` combined with an approved `FX-COMPILER` diagnostic variant. | Preserve exit status, error diagnostics, paths/line references, and original recovery. | Benchmark Plan category 1; REQ-05/11/12 |
| **W2 — repeated test output** | `FX-TESTS` with many synthetic successes and a few failures. | Detect the failure signals and evaluate task success; do not reward merely shorter output. | Benchmark Plan category 2; REQ-09/11 |
| **W3 — large file inspection** | `FX-LARGE` with a request for selected ranges only. | Retrieve exact requested ranges and preserve the complete original. | Benchmark Plan category 3; REQ-02/04 |
| **W4 — multi-step debugging** | `FX-MULTISTEP` requiring later retrieval of previously summarized output. | Preserve identity, ordering, traceability, and full-original fallback. | Benchmark Plan category 4; REQ-03/04/11 |
| **W5 — small tasks** | `FX-SMALL` with fixed task input and outcome. | Measure overhead and report neutral or negative results rather than assuming benefit. | Benchmark Plan category 5; REQ-09/15 |

### 6.2 Baseline and candidate rules

1. **Freeze the comparison before seeing results.** Record the baseline and candidate commits, the exact optimization boundary, task definition, fixture IDs, prompt/template, tool set, model/provider and versions, model settings, retry limits, cache policy, and environment.
2. **Use an actual reference path.** The baseline may be an approved unoptimized reference implementation or another explicitly approved reference. If no baseline exists, V4 is `BLOCKED`; a hypothetical baseline is not a measurement.
3. **Change only the approved variable.** Baseline and candidate must receive the same task, inputs, tools, model/provider/settings, environment, and evaluation rubric. Any intentional cache or provider variation must be declared and analyzed separately.
4. **Interleave and balance repetitions.** Use the same number of repetitions for both variants and interleave their order where practical to reduce drift. Keep warm-up runs separate and report them; never discard unfavorable trials selectively.
5. **Proposed repetition default:** at least **3 independent repetitions per variant per workload**, subject to owner approval. This is a protocol proposal, not an observed result or a statistical guarantee. Increase repetitions when variance or provider nondeterminism requires it, and report all raw trials.
6. **Retain failures and fallbacks.** A crashed, timed-out, retried, or fallback run remains in the dataset and is reported separately; it is not silently replaced by a successful rerun.
7. **Predeclare quality acceptance.** Approve the task-success rubric, defect severity rules, human-review method (if used), and any non-inferiority margin before comparing results. Critical integrity, privacy, or security failures cannot be averaged away.

### 6.3 Metrics and accounting

All values must be raw measurements or clearly labelled estimates. No benchmark measurement or numerical saving is supplied in this report.

| Metric group | Required measurement | Reporting safeguard |
|---|---|---|
| **Tokens** | Provider-reported input tokens, output tokens, cached input tokens, and cache read/write quantities where exposed; separately record tokenizer/version-based estimates. | Do not compare estimates from different tokenizers as exact equivalents. Define billable units per provider and avoid double-counting cached and non-cached input. |
| **Bytes / storage** | Bytes captured, stored, summarized, sent downstream, retrieved, and any storage overhead. | Bytes are not a substitute for tokens, cost, latency, or quality. Record units and whether ranges are byte-based or character-based. |
| **Calls and retries** | Model calls, tool calls, summarization calls, retrieval calls, retries, and repair loops for each variant. | Include extra calls introduced by optimization; report fallback and failure counts. |
| **Monetary cost** | Actual provider invoice/usage charges where available, and separately estimated cost using declared prices, currency, date, and provider/accounting semantics. | `C_total` must include model input/output, applicable cache charges, retries, summarization/retrieval calls, and other approved charges. Do not present an estimate as actual cost or double-count cache charges. |
| **Time** | End-to-end wall-clock time for the whole task, plus capture, storage, summarization, retrieval, model/tool, retry, and queue components where measurable. | Measure start/end directly. If components overlap, do not simply add them as if sequential; record the overlap and environment. Report distribution and variance, not only a best run. |
| **Resources** | Local CPU and RAM use, and storage/network use where relevant. | Record OS, architecture, hardware, and measurement method; do not convert local resource use to money without an approved model. |
| **Quality** | Task success, same-test pass rate where applicable, defects by severity, human-review findings, required diagnostics, exit status, source references, original recoverability, and fallback rate. | Use the same rubric for both variants. Report critical failures separately and per workload; never use summary length as a quality proxy. |
| **Derived deltas** | Absolute and relative token, cost, and time differences, with formulas and units shown. | For example, `Δcost = C_candidate − C_baseline`; negative means lower cost. A percentage is shown only when units are comparable and the baseline denominator is non-zero. |

#### Measurement formulas (definitions, not results)

- **Tokens:** calculate input, output, and cached quantities separately unless a provider's documented accounting explicitly supports a combined total. For a comparable total `T`, `ΔT = T_candidate − T_baseline` and `token reduction % = 100 × (T_baseline − T_candidate) / T_baseline`, only when the baseline is non-zero and both sides use the same tokenizer/accounting. Otherwise report the raw values and mark the relative comparison unavailable.
- **Cost:** `ΔC = C_candidate − C_baseline`; negative means lower cost. `cost reduction % = 100 × (C_baseline − C_candidate) / C_baseline` only for comparable actual or comparable estimated amounts with a non-zero baseline. Keep actual and estimated series separate and never mix their currencies or price dates.
- **Time:** `Δt = t_candidate − t_baseline`, using measured end-to-end wall-clock time for the complete task. `time reduction % = 100 × (t_baseline − t_candidate) / t_baseline` only for the same environment and a non-zero baseline. Report the distribution across repetitions rather than only a single fastest run.
- **Quality:** `success rate = successful tasks / attempted tasks`, `fallback rate = tasks with fallback / attempted tasks`, and `original recovery rate = tasks with exact required original recovery / attempted tasks`. Use the same denominator and task set for both variants. Report defects and critical failures by severity; apply the pre-approved non-inferiority margin to the agreed quality metric, with critical integrity/privacy/security failures treated as automatic gate failures.

### 6.4 How to prevent misleading comparisons

- Never compare different tasks, fixtures, prompts, model versions, provider settings, retries, or environments as if they were equivalent.
- Never compare provider-reported tokens with estimates from another tokenizer and call the difference exact savings.
- Never count only the visible prompt or summary size while omitting summarization calls, retrieval, retries, storage, network, cache effects, or local overhead.
- Never treat fewer characters or tokens as automatically better. Evaluate correctness, required evidence, traceability, security, and task outcome.
- Never hide a fallback to the full original or disable optimization in only one variant without declaring it.
- Never select only successful repetitions or report a best-case run as the result.
- Never average away a critical quality, integrity, privacy, or security failure.
- Never compare actual and estimated charges as though they were the same measurement; label price date, currency, and provider semantics.
- Never claim a numerical saving from a single run or without an approved baseline and controlled repetitions.
- Keep all task inputs synthetic or explicitly approved; do not leak private logs or credentials into benchmark evidence.

### 6.5 Required report format and raw evidence

A future V4 report must contain, for every workload and repetition:

- Baseline/candidate commit and optimization boundary.
- Fixture IDs, exact generated input sizes, task definition, and expected outcome.
- Environment: OS, architecture, CPU/RAM, runtime, storage, and relevant versions.
- Model/provider/version/settings, token/cache accounting, price/currency/date when applicable.
- Raw tokens, bytes, calls, retries, cache metadata, cost (actual or estimated), wall-clock/components, CPU/RAM, quality outcomes, errors, and fallbacks.
- Repetition number, whether warm-up or excluded, and the reason for any exclusion (with the excluded data retained).
- Aggregate mean/median, range, variance or an appropriate dispersion measure, and limitations. Small repetition counts must not be presented as proof of statistical significance.
- Negative, neutral, and failed comparisons, plus known limitations.

The current discovery report intentionally contains no raw benchmark results and no claim of improvement.

## 7. Acceptance criteria for future test and benchmark work

A future implementation/validation task must satisfy all of the following before making a claim:

- [ ] Every test has an ID, requirement or `PS` mapping, fixture, setup, action, expected outcome, environment, and approved command.
- [ ] Original artifacts remain retrievable under the declared integrity/encoding guarantee, and summary references resolve to source ranges.
- [ ] Required error signals, exit statuses, paths, and line references survive summarization; ambiguous evidence triggers visible full-original fallback.
- [ ] Truncation, Unicode/encoding, large output, corruption, privacy/security, and failure-mode cases have observed results or are explicitly marked `BLOCKED`/`NOT RUN`.
- [ ] Baseline and candidate use the same workload, inputs, provider/settings, environment, repetitions, and quality rubric.
- [ ] Token, cost, time, resource, call/retry/cache, and quality metrics are reported with estimates distinguished from measurements.
- [ ] Repetitions, raw results, variance, failures, and limitations are retained; negative and neutral results are not omitted.
- [ ] No numerical savings or production-readiness claim is made without V4 evidence and the required quality gate.
- [ ] No private data or secrets are included; no unapproved dependency, build, CI, or settings change is introduced.

## 8. Required environments and limitations

| Stage | Required environment / entry condition | Current limitation |
|---|---|---|
| V0 | Repository documentation and a documentation diff review. | Completed only as a documentation review; no runtime claim. |
| V1 | Owner/A1/A3-approved language, runtime, build system, and applicable static tools. | Unknown; no source or toolchain exists in the base. |
| V2 | Approved test runner, test/fixture paths, synthetic fixture data, and implemented interfaces. | Unknown and not authorized for this task; no tests run. |
| V3 | Declared first host, CLI/API, one approved real-tool integration, and explicit approval/network policy. | First host and integration are undecided; no end-to-end run. |
| V4 | Frozen baseline/candidate, controlled workload definitions, provider/accounting metadata, and resource measurement. | No baseline/candidate or measurements; V4 blocked. |

The portable core should be tested on the host/OS/architecture matrix selected by the owner. Windows, Linux, macOS, Android, local models, and external providers are not assumed to be supported simultaneously; they remain later or explicitly scoped decisions. No security certification, compatibility claim, or production-readiness claim is made.

## 9. Risks and owner decisions

### 9.1 Risks

| Risk | Impact | Proposed mitigation / boundary |
|---|---|---|
| No product code or test harness exists | V1–V4 cannot produce evidence; a design could be mistaken for a test result. | Keep all runtime items `BLOCKED`/`NOT RUN`; require a separate approved implementation/validation task. |
| Summaries omit required evidence | Incorrect task outcome or hidden data loss. | Source references, required diagnostics, integrity checks, quality rubric, and full-original fallback. |
| Originals may contain secrets while summaries/logs must be redacted | Privacy leak or conflict with the reversibility requirement. | Owner-approved retention, redaction, permissions, and deletion policy; synthetic fixtures only. |
| Path traversal, symlinks, tampering, or prompt injection | Artifact escape, unauthorized action, or data exfiltration. | Containment, approval gates, untrusted-data handling, integrity verification, and explicit failure behavior. |
| Tokenizers/providers/cache accounting differ | Misleading token or cost comparisons. | Provider-specific raw accounting, labelled estimates, and controlled baseline/candidate measurements. |
| Extra calls, retries, storage, and local overhead | Apparent savings disappear in total cost or latency. | Count the complete workflow and report small-task/negative outcomes. |
| Undecided language/storage/API/test framework | Tests cannot be reproducible or may encode assumptions. | Resolve `DEC-01`–`DEC-04` before implementing tests; do not select a framework in this report. |
| Provider nondeterminism and too few repetitions | Unstable or overconfident quality/performance conclusions. | Predeclare repetitions, interleave runs, retain variance, and avoid significance claims with insufficient data. |
| Arena branch name differs from repository convention | Confusion about provenance or base. | Use and disclose the actual Arena branch; do not claim use of `agent/a4/...` or switch branches. |

### 9.2 Decisions requiring owner / designated owner approval

| Decision | Question to resolve | Why it blocks or changes the plan |
|---|---|---|
| **DEC-01** | Which language/runtime, build system, test runner, and static-check commands will be approved? | Required for V1/V2 commands and reproducible test implementation. No dependency or framework is assumed here. |
| **DEC-02** | What is the first host and the approved CLI/API/real-tool integration scope? | Required for V3 and for deciding which integration tests are in MVP scope. |
| **DEC-03** | What storage format, artifact ID rule, hash algorithm, byte/character range semantics, encoding guarantee, and retention/deletion policy apply? | Required to write exact integrity, encoding, retrieval, and security assertions. |
| **DEC-04** | Which immutable baseline and candidate/optimization boundary will be compared? | Required for V4; without it no saving or regression claim is meaningful. |
| **DEC-05** | Which workload sizes, task-success rubric, defect severities, human-review method, repetition count, and quality non-inferiority margin are approved? | Required before running or interpreting a benchmark; thresholds must be set before results are seen. |
| **DEC-06** | How will each provider report tokens/cache/cost, which prices/currency/date are used, and how are local costs handled? | Required for total-cost and cache comparisons; estimates and actual costs must remain separate. |
| **DEC-07** | What are the approved secret-redaction, original-retention, network, approval, permissions, encryption, and deletion policies? | Required for privacy/security tests and to resolve the original-versus-redaction tension. |
| **DEC-08** | Where will future tests, fixture files, raw benchmark results, dependencies, build files, or CI live, and who approves them? | TASK-004 cannot create or modify them; later scope and path ownership must be explicit. |
| **DEC-09** | Should the Arena-assigned branch naming difference be recorded in project workflow guidance? | The actual branch is fixed for this session; this is a workflow decision, not a reason to rename or switch branches. |

## 10. V0 verification record and handoff

- Read the required documents and relevant MVP, measurement, architecture, and security documents listed in section 1.
- Confirmed at inspection and after `git fetch origin main` that `HEAD` and `origin/main` were `715eec9d951e6480cb0d53ce3705d34dca9cf344`; fetch exited `0`.
- Pre-commit scope check: `git diff --cached --check` exited `0`; `git diff --cached --name-only` listed only `reports/discovery/A4-test-strategy.md`; `git status --short` showed only that file as added. These are documentation/scope checks, not application tests.
- **Tests:** NOT RUN. No unit, integration, regression, security, or failure-mode test was implemented or executed.
- **Benchmarks:** NOT RUN / BLOCKED. No baseline, candidate, workload execution, raw measurement, or numerical saving was produced.
- **Fixtures:** specifications only; no fixture files were created.

Handoff: A1/A3/A5 and the owner must resolve the decisions above and assign separate paths before implementation. The human owner alone authorizes any merge to `main`; this task does not merge a PR.
