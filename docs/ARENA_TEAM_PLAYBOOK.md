# Five-Agent Arena Team Playbook

**Project:** OpenAgent-Efficiency  
**Operating mode:** Hybrid (parallel independent work + sequential dependency gates)  
**Team size:** Five Arena conversations  
**Repository:** `najmaldeene0-cloud/OpenAgent-Efficiency`  
**Default branch:** `main`

## 1. Operating model

The five conversations are separate workers, not a shared memory or an automatically coordinated swarm. The project owner assigns tasks and approves decisions. GitHub records accepted work. Arena conversations must not assume that another conversation has completed a task unless the relevant commit or PR is visible in GitHub.

Use parallel execution only for tasks with independent outputs and non-overlapping file ownership. Use sequential execution whenever one task depends on another task's decisions, APIs, files, or test fixtures.

## 2. Five roles

| ID | Role | Primary responsibility | Default write scope |
|---|---|---|---|
| A1 | Architect & task planner | Requirements, architecture decisions, dependency map, task breakdown | Assigned architecture/spec documents only |
| A2 | Research & repository analyst | Inspect existing repository, compare candidate tools/projects, verify licenses and technical facts | Assigned research/audit documents only |
| A3 | Implementation engineer | Implement one approved, bounded MVP task | Only implementation paths listed in the task |
| A4 | Test & benchmark engineer | Test strategy, fixtures, regression tests, reproducible benchmarks | Test/benchmark paths listed in the task |
| A5 | Independent reviewer & integration shepherd | Review diffs, check security/scope/evidence, maintain integration checklist | Review reports and explicitly assigned integration docs; no merge authority |

**Important:** A5 coordinates integration but does not merge. Only the human project owner authorizes a merge to `main`. A3 does not approve its own PR. A1 cannot silently change an approved task's scope.

## 3. Hybrid execution sequence

### Phase 0 — Shared briefing (sequential, before work)
1. The owner shares the same project link and this playbook with all five Arena conversations.
2. Each agent reads `README.md`, `AGENTS.md`, and the relevant documents in `docs/`.
3. A1 prepares a task breakdown with dependencies and exclusive file ownership.
4. The owner approves the task list before any implementation begins.

### Phase 1 — Parallel discovery (independent)
A1: review requirements and identify architecture decisions still open.  
A2: audit repository state and research relevant existing solutions, with source links and license evidence.  
A4: prepare test strategy and baseline measurement design from current requirements.  
A5: independently inspect security, privacy, threat assumptions, and contribution risks.  
A3: do not implement product code yet; inspect the repository and report implementation prerequisites only.

These tasks must write to separate, explicitly assigned files. If two tasks need the same file, one is deferred or the owner assigns a single editor.

### Phase 2 — Decision gate (sequential)
A1 consolidates proposals and records architecture decisions. A2, A4, and A5 review only the decisions relevant to their areas. The owner resolves disagreements and approves the MVP scope. No implementation begins until the decision gate is passed.

### Phase 3 — Parallel implementation and validation
A3 implements one approved feature at a time on its own branch. A4 can create tests/fixtures in parallel only when the expected interface is stable and its files do not overlap A3's files. A1 updates specifications only through a separately approved task. A2 researches unresolved questions without editing implementation files. A5 reviews completed PRs independently.

### Phase 4 — Sequential integration
1. A5 checks PR scope, conflicts, security, evidence, and compatibility.
2. A4 runs the agreed tests against the candidate branch or merged staging state.
3. A3 fixes implementation defects on the same task branch or a follow-up branch.
4. The owner reviews and merges the PR.
5. The next dependent task starts from the updated `main`.

### Phase 5 — Release / milestone gate
A1 confirms requirements coverage; A4 reports test status; A5 reports review findings; A3 reports build/run status. The owner decides whether the milestone is complete. No agent may label the product production-ready based only on a successful build.

## 4. Branch and PR convention

Branch pattern:

```text
agent/a1/task-001-requirements-map
agent/a2/task-002-ecosystem-audit
agent/a3/task-003-repository-recon
agent/a4/task-004-test-strategy
agent/a5/task-005-security-review
```

Use a unique task ID and a short descriptive suffix. Branches must be created from the latest `main`, unless the task contract explicitly names another base. Each branch has one owner and one task. Open a PR to `main`; keep it draft until the task is ready for review. Do not merge, force-push, or change branch protection.

PR title pattern: `[A3][TASK-003] Implement bounded capture storage`

PR body must link the task contract and include changed paths, acceptance criteria checklist, test evidence, risks, and known limitations.

## 5. File ownership and collision prevention

Before work starts, the task coordinator publishes a path ownership table. Each path has exactly one active writer. Read-only reviewers may inspect any path but must not edit it.

Rules:
- No two agents edit the same file concurrently.
- No agent edits a file outside its allowlist.
- Shared interface/schema changes require a decision record and owner approval before implementation.
- If a task discovers it needs another agent's file, stop and request a coordinated handoff; do not edit around the conflict.
- If a conflict appears, the task owner resolves it with the original author. Never use an automatic conflict resolution that drops unknown changes.

## 6. Verification levels

The authoritative gate definitions are the owner-approved **OD-08** in `docs/OWNER-DECISIONS.md`. This section must remain aligned with OD-08; do not redefine a gate locally.

- **V0 — Documentation and repository hygiene:** documentation traceability and repository hygiene checked. This does not establish runtime behavior.
- **V1 — Deterministic unit behavior:** deterministic unit-level behavior verified once implementation exists.
- **V2 — Integration and storage integrity:** integration behavior, storage transactions, exact-recovery behavior where explicitly enabled, and integrity verification are tested; corruption and interrupted-write recovery must be covered.
- **V3 — Security, failure and regression:** security controls, failure modes and regression scenarios verified.
- **V4 — Controlled benchmark:** compare a candidate against an unchanged baseline using equivalent tasks and inputs; provider, model and tokenizer settings; environment and quality rubric; and repeated runs. Retain reproducible raw results. Report total cost, latency, token use, retries, cache effects and quality together, and explicitly assess quality non-regression. Define the corpus, repetition count and acceptance/regression thresholds in the implementation test plan before running V4. If any equivalence control or raw evidence is missing, do not make an efficiency/performance claim.

A task must state its required verification level and provide evidence for that level. Passing a lower level does not imply passing a higher one. V4 is the only gate that supports efficiency/performance claims; do not claim token, cost, latency or quality improvements without reproducible V4 evidence and an explicit quality non-regression assessment. These detailed controls are mandatory under OD-08 and may not be weakened by a local summary. If the required environment or evidence is unavailable, report `BLOCKED` or `NOT RUN`, never `PASS`.

## 7. Daily / per-task coordination protocol

Each agent reports only:
- `STARTED`: task ID, branch, owned paths, base SHA.
- `BLOCKED`: exact blocker, evidence, decision needed.
- `READY FOR REVIEW`: PR, commit SHA, tests, evidence, known gaps.
- `DONE`: only after the owner accepts/merges the PR.

Do not send vague status such as "almost finished". Agents must check GitHub before assuming the status of another task.

## 8. First recommended work batch

After the owner confirms the team setup, start with separate discovery tasks:
- TASK-001 (A1): requirements map and unresolved decision register.
- TASK-002 (A2): repository and ecosystem audit; candidate comparison with primary sources and license links.
- TASK-003 (A3): repository reconnaissance only; no product implementation until TASK-001 and the owner-approved MVP scope are complete.
- TASK-004 (A4): test strategy and baseline benchmark protocol for the planned MVP.
- TASK-005 (A5): security/privacy review of the current design and agent workflow.

This batch is intentionally not five simultaneous code changes. It is parallel analysis followed by a decision gate.

## 9. Success criteria for the team

The workflow is successful when:
- each task has one accountable owner and explicit file boundaries;
- no agent writes directly to `main`;
- independent work is parallelized without overlapping writes;
- dependent work waits for approved decisions;
- every PR has reproducible evidence and independent review;
- failed, blocked, and unrun tests are disclosed;
- the owner retains final authority over scope and merges.
