# Project Vision

## 1. Problem

AI-assisted workflows can waste resources through repeated context, oversized tool outputs, redundant reads, unnecessary model calls, and poor task routing. Naive compression can also remove facts needed for correct decisions or disrupt provider-side prompt caching.

The project addresses the complete workflow cost rather than optimizing a single token counter.

## 2. Vision

Build an open-source, local-first orchestration layer that helps people and developer tools complete tasks with less unnecessary computation and data transfer while preserving quality, evidence, privacy, and user control.

## 3. Intended users

- Developers using AI coding assistants.
- Users running local models or local automation.
- Teams that need transparent control over model routing and usage.
- Integrators who want reusable context and tool-output optimization components.

## 4. Product principles

- **Local-first:** core storage, filtering, measurement, and retrieval work without a cloud service.
- **Provider-independent:** external model integrations are optional adapters.
- **Reversible:** original outputs remain available; summaries point back to source artifacts.
- **Evidence-based:** report measured task cost and quality, not marketing estimates.
- **Safe by default:** sensitive operations require approval.
- **Composable:** expose libraries, CLI, and APIs before committing to a single UI.
- **Portable:** keep the core independent of Android-specific APIs.

## 5. Initial scope

The first milestone focuses on tool-output capture, structured summarization, local artifact storage, and selective retrieval. Context routing and model-provider integration come later.

## 6. Success criteria

The MVP succeeds only if, on a defined benchmark:

1. Original output can be recovered byte-for-byte (or with a documented encoding guarantee).
2. Summaries preserve required error signals, exit status, paths, and relevant line references.
3. The amount of context sent downstream decreases on suitable tasks.
4. Total task cost does not increase after accounting for extra calls, cache effects, and retries.
5. Task correctness is non-inferior to the baseline within a predeclared evaluation method.
6. Failure cases are visible and fall back to the original output.

No numerical savings target is promised until a baseline is measured.

## 7. Out of scope

A full mobile agent, autonomous code modification, hosted multi-user service, marketplace, and broad multi-agent delegation are not part of MVP 0.1.
