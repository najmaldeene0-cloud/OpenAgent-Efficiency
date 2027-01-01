# TASK-004 — Test and benchmark strategy

- Agent: A4 — Test & benchmark engineer
- Status: APPROVED FOR DISCOVERY
- Base: latest `main`; work on a unique A4 branch
- Allowed write path: `reports/discovery/A4-test-strategy.md` only
- Forbidden: product source code, test implementation files, other reports, `main`

## Objective
Design a test and benchmark plan for the documented MVP: capture tool output, preserve the full original, create a structured/reversible summary, and support targeted retrieval. Do not implement tests or benchmark code yet.

## Deliverables
Create `reports/discovery/A4-test-strategy.md` containing:
1. Unit, integration, regression, privacy/security, and failure-mode test cases.
2. Deterministic synthetic fixtures and expected outcomes.
3. Data-integrity tests proving originals remain retrievable and summaries trace to source.
4. Benchmark workload, baseline, metrics, repetitions, and reporting format.
5. Quality checks that prevent a shorter summary from being treated as automatically better.
6. Required test environments and known limitations.

## Acceptance criteria
- Every test maps to a documented requirement or is labelled as a proposed safeguard.
- Benchmarks compare baseline and candidate under the same workload.
- No fabricated benchmark values and no product/test code changes.

## Verification
V0: review coverage and reproducibility of the proposed procedure. No claim that tests or benchmarks were executed.
