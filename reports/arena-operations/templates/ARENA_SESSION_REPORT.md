# ARENA SESSION REPORT — Required Handover

> Submit this report at the end of every Arena session, including blocked or failed sessions. Do not leave required fields blank: use UNKNOWN, NOT CHECKED, or NOT RUN.

## Identity and task contract
- **Role:** A1 / A2 / A3 / A4 / A5
- **Task ID:**
- **Arena Session ID:** exact ID or UNKNOWN
- **Environment label / URL:**
- **Start time UTC:**
- **End time UTC:**
- **Instruction Prompt ID(s):**
- **Task contract / source:**

## Git state
- **Repository:**
- **Actual branch:**
- **Base branch and SHA:**
- **Initial HEAD SHA:**
- **Final HEAD SHA:**
- **Initial git status:**
- **Final git status:** include modified, staged, untracked files
- **Commit SHA(s):**
- **Push command and exit code:**
- **Remote branch verified:** YES / NO / UNKNOWN
- **PR URL and current state:**

## Environment
- **OS / architecture:**
- **Tool versions and exact commands:**
- **Relevant environment limitations:**
- **Local execution/session still alive at handoff:** YES / NO / UNKNOWN, with evidence and timestamp

## Work performed
1. What was requested?
2. What was actually completed?
3. Files changed and rationale:
4. What was deliberately not done?
5. Did the scope or allowed paths change? If yes, cite explicit approval.
6. Any conflicts with OD-01..OD-10 or AGENTS.md?

## Commands and verification evidence
| Command | Purpose | Exit code | Exact result / artifact |
|---|---|---:|---|
| | | | |

For each check, label PASS / FAIL / BLOCKED / NOT RUN. Include test names, counts, logs, and reproduction details where safe. Do not describe zero discovered tests as a passing product test.

## Failures, root causes, and recovery
- **Failure / symptom:**
- **Root cause:** CONFIRMED / HYPOTHESIS / UNKNOWN
- **Evidence:**
- **Fix applied:** or NONE
- **Commit / patch:**
- **Regression check:** exact result or NOT RUN
- **Remaining risk:**

## Handover
- **Uncommitted / untracked work remaining:**
- **Work pushed but not in a PR:**
- **PR review state / requested changes:**
- **Incomplete acceptance criteria:**
- **Blockers / owner decisions required:**
- **Recommended next action and why:**
- **Next owner:**
- **Evidence links:**

## Integrity declaration
I have distinguished observed facts from assumptions, reported all known failures, and have not claimed tests/builds/pushes that I did not execute and observe.

- **Agent:**
- **Date:**
