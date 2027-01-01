# TASK-001 — Requirements map and decision register

- Agent: A1 — Architect & task planner
- Status: APPROVED FOR DISCOVERY
- Base: latest `main`; work on a unique A1 branch
- Allowed write path: `reports/discovery/A1-requirements-map.md` only
- Forbidden: all product source code, other reports, `main`, workflows/settings

## Objective
Read the existing project vision, architecture, roadmap, feature matrix, benchmark plan, security document, repository audit, and README. Produce a traceable requirements map and list unresolved decisions. Do not invent product requirements.

## Deliverables
Create `reports/discovery/A1-requirements-map.md` containing:
1. Requirements grouped by functional, non-functional, privacy/security, cost, and usability.
2. Source document/path for every requirement.
3. Acceptance criteria phrased as observable outcomes.
4. Unresolved questions and why each blocks or does not block the MVP.
5. Proposed dependency order for the first MVP tasks.
6. Explicit assumptions, clearly labelled as assumptions.

## Acceptance criteria
- Every stated requirement links to an existing repository source or is labelled as a proposal.
- Conflicts and gaps are listed, not silently resolved.
- No product code or other agent-owned file changed.

## Verification
V0: check links, consistency, and traceability. Report the exact files read and any inaccessible files. Do not claim runtime tests.
