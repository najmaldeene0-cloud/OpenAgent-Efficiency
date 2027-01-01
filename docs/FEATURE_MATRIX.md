# Feature Matrix

**Status:** Initial hypotheses; verify each item against source code before implementation.

| Capability | Candidate source / inspiration | Proposed treatment | Verification required |
|---|---|---|---|
| Context efficiency skills | claude-token-skills | Reimplement provider-neutral principles | Inspect repository, license, behavior |
| Delegate reading | claude-token-skills and related tools | Evaluate; avoid extra model calls unless worthwhile | Measure total calls and cost |
| Tool-output compaction | TokenSaver / RTK-style tools | Reuse ideas; implement reversible local artifact references | Inspect parser behavior and license |
| Local artifact storage | TokenSaver-style approach | Build core storage abstraction | Integrity, retention, privacy tests |
| Hooks / agent integration | Claude Code and other agent hooks | Adapter layer, not hard dependency | API and compatibility audit |
| Model routing | Existing model routers and provider APIs | Later optional module | Provider terms, pricing, cache behavior |
| Android local execution | Google AI Edge Gallery and Android APIs | Feasibility study only | Device permissions, app extension points |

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

Do not copy code until license and provenance are confirmed. Ideas may be independently reimplemented, but copied code and assets must comply with their licenses.
