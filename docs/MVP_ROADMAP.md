# MVP Roadmap

## Stage 0 — Discovery (current)

- [ ] Confirm project requirements and supported first host.
- [ ] Audit candidate repositories, code, maintenance, dependencies, and licenses.
- [ ] Define benchmark tasks and baseline measurement.
- [ ] Choose implementation language and storage format.
- [ ] Threat-model artifact storage and command execution.

**Exit gate:** architecture and reuse decisions documented with evidence.

## Stage 1 — Local output engine

- [ ] Capture output and exit status.
- [ ] Store full original output locally.
- [ ] Generate stable artifact IDs and integrity hashes.
- [ ] Parse common compiler/test output deterministically.
- [ ] Generate compact summaries with source references.
- [ ] Retrieve exact source ranges.
- [ ] Add unit tests for truncation, encoding, large output, and corruption.

**Exit gate:** originals recover correctly and summary references resolve.

## Stage 2 — CLI and integrations

- [ ] Add a minimal CLI.
- [ ] Add one integration with a real tool workflow.
- [ ] Add configuration and safe defaults.
- [ ] Add structured logs with secret redaction.

## Stage 3 — Benchmark and quality gate

- [ ] Run baseline and optimized variants on the same tasks.
- [ ] Measure total model input/output, calls, retries, cache effects, latency, and cost.
- [ ] Evaluate task correctness using tests and review criteria.
- [ ] Document regressions and unsuitable workloads.

**Exit gate:** publish reproducible results, including negative results.

## Stage 4 — Optional model routing

- [ ] Define provider-neutral adapter interface.
- [ ] Add local-model adapter where practical.
- [ ] Add external providers as opt-in adapters.
- [ ] Show provider, estimated cost, and data destination before use.
- [ ] Never require a paid API for core local features.

## Stage 5 — Platform expansion

- [ ] Windows and Linux packaging.
- [ ] Android feasibility prototype and permission review.
- [ ] User-facing interface only after core APIs stabilize.

## Release policy

Do not call a milestone complete unless tests, known limitations, and reproducible instructions are included. Do not publish savings claims without benchmark methodology and raw results.
