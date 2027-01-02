# Feature Matrix

**Status:** Initial hypotheses and later-phase candidates. Verify each item against source code before implementation. This matrix does not override the approved Stage 1 boundary or owner decisions.

| Capability | Candidate source / inspiration | Proposed treatment | Stage / verification required |
|---|---|---|---|
| Context efficiency skills | claude-token-skills | Reimplement provider-neutral principles only where they fit the local core | Stage 1 design review; inspect provenance and license |
| Delegate reading | claude-token-skills and related tools | Evaluate only if it reduces total work without adding unnecessary model calls | Later evaluation; measure total calls, cost, and quality |
| Tool-output compaction | TokenSaver / RTK-style tools | Produce traceable summaries and bounded references to the stored representation; do not promise recovery of redacted raw content | Stage 1; parser correctness, redaction, retrieval, and privacy tests |
| Local artifact storage | TokenSaver-style approach | Local SQLite metadata plus separate payload files; redacted payload by default; raw preservation only through explicit scoped opt-in to a local encrypted vault | Stage 1; integrity, atomicity, path containment, key handling, retention, deletion, and privacy tests |
| Hooks / agent integration | Claude Code and other agent hooks | Keep as replaceable adapters; no hook or external-tool execution in the Stage 1 core | Later phase; API, data-flow, permission, and compatibility audit |
| Model routing | Existing model routers and provider APIs | Optional later-phase module; no provider calls or outbound data in Stage 1 | Stage 4 candidate; provider terms, pricing, cache behavior, explicit opt-in, and data disclosure |
| Android local execution | Google AI Edge Gallery and Android APIs | Feasibility study only; not a Stage 1 host or support claim | Stage 5 candidate; device permissions, app extension points, and platform tests |

## Evaluation rubric

Score each candidate from 1–5 for:

- Functional relevance.
- Code quality and test coverage.
- Maintenance activity.
- License compatibility.
- Dependency/security posture.
- Portability.
- Integration effort.
- Evidence of actual cost reduction.

Do not copy code until license and provenance are confirmed. Ideas may be independently reimplemented, but copied code and assets must comply with their licenses. Candidate selection is not dependency approval; OD-07 and the owner-approved dependency review process remain controlling.
