# Arena Task Contract Template

Copy this template for every task. Do not start implementation until all required fields are completed and the owner has approved the task.

```markdown
# TASK-XXX: <short title>

- Agent ID / role:
- Status: PROPOSED | APPROVED | IN_PROGRESS | BLOCKED | READY_FOR_REVIEW | ACCEPTED
- Priority:
- Task owner:
- Created:
- Target milestone:

## Objective
One precise outcome. State what must change and what must not change.

## Context and source of truth
- Relevant repository paths:
- Relevant decisions / issue links:
- Current base branch and expected base SHA:

## Dependencies
- Required completed tasks / PRs:
- Interfaces or decisions that must be stable:

## Allowed paths
- Exact files/directories this agent may create or edit:

## Forbidden paths
- Files/directories that must not be changed:
- Protected areas (always includes main, secrets, workflows/settings unless explicitly approved):

## Deliverables
- Expected code/docs/tests/artifacts:
- Required PR title and target branch:

## Acceptance criteria
- [ ] Observable criterion 1
- [ ] Observable criterion 2
- [ ] No unrelated changes
- [ ] Existing behavior preserved where required

## Verification plan
- Required level: V0 | V1 | V2 | V3 | V4
- Exact commands:
- Required environment:
- Expected result:
- Evidence location:

## Risks and stop conditions
- Known risks:
- Stop and ask if:

## Completion report
- Branch:
- PR URL:
- Commit SHA:
- Changed paths:
- Commands actually run and exit codes:
- Results: PASS / FAIL / BLOCKED / NOT RUN:
- Evidence/artifacts:
- Known limitations:
- Confirmation of path scope and secret hygiene:
```

## Task quality rule

A task is not ready if it uses vague verbs such as "improve", "fix everything", "make it robust", or "optimize" without observable acceptance criteria. Split broad work into smaller tasks. Never invent expected results after the implementation is complete.
