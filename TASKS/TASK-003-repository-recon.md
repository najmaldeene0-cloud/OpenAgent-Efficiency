# TASK-003 — Implementation readiness reconnaissance

- Agent: A3 — Implementation engineer
- Status: APPROVED FOR DISCOVERY ONLY
- Base: latest `main`; work on a unique A3 branch
- Allowed write path: `reports/discovery/A3-implementation-recon.md` only
- Forbidden: all product source code, dependency manifests, build workflows, other reports, `main`

## Objective
Inspect the repository and determine what is technically present versus planned. Do not implement features or add dependencies during this task.

## Deliverables
Create `reports/discovery/A3-implementation-recon.md` containing:
1. Current directory/file inventory.
2. Languages, build systems, runtimes, and test infrastructure actually present (or explicitly absent).
3. Smallest viable implementation sequence consistent with current documents.
4. Technical unknowns and blockers.
5. Commands attempted, environment details, and observed exit codes.
6. What must be decided before coding can begin.

## Acceptance criteria
- No product code, dependency, workflow, or configuration changed.
- Distinguish inspected facts from recommendations.
- Do not claim a build or tests passed unless executed and observed.

## Verification
V0/V1 only where tools are available. Mark unavailable checks BLOCKED or NOT RUN, with reason.
