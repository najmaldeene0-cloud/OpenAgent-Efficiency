# Benchmark Plan

## Objective

Determine whether the engine reduces total cost for equivalent completed tasks without reducing correctness.

## Baseline vs optimized

Run the same task, inputs, model/provider, model settings, and environment in baseline and optimized modes. Repeat trials where practical and record variance.

## Metrics

- Model input tokens and output tokens (provider-reported where possible).
- Cached input tokens and cache read/write costs, when exposed.
- Number of model calls, tool calls, retries, and repair loops.
- Estimated and actual monetary cost, clearly distinguished.
- Bytes captured, stored, summarized, and sent downstream.
- Wall-clock time and local CPU/RAM use.
- Task success, test pass rate, defects, and human review findings.

## Workload categories

1. Large compiler/build logs.
2. Test output with many repeated successes and a few failures.
3. Large file inspection where only selected ranges are needed.
4. Multi-step debugging with retrieval of previously summarized output.
5. Small tasks where optimization overhead may exceed savings.

## Quality safeguards

- Preserve original artifacts.
- Keep exit codes and error diagnostics.
- Include source references in summaries.
- Trigger full retrieval on ambiguity or missing evidence.
- Record every fallback to original output.
- Do not compare token estimates from different tokenizers as exact equivalents.

## Reporting

Publish task definitions, environment, model/provider/version, raw measurements, repetitions, failures, and analysis. Report negative or neutral results. Never use output-character reduction as a substitute for end-to-end cost savings.
