# Arena Exchange Record

> Copy once per prompt/response exchange. Do not leave unknown facts blank; write UNKNOWN. Preserve the prompt and response verbatim only when the exact text is available and safe.

## Identity
- **Exchange ID:**
- **Conversation ID / title:**
- **Task ID:**
- **Prompt ID:**
- **Response ID:**
- **Agent role:** A1 / A2 / A3 / A4 / A5
- **Arena Session ID:**
- **Coordinator:**
- **Owner as Arena bridge:** YES

## Prompt lifecycle timestamps
| Event | Timestamp (ISO 8601 with offset) | Source | Precision | Notes |
|---|---|---|---|---|
| Prompt authored | UNKNOWN | UNKNOWN | UNKNOWN | |
| Prompt delivered to owner | UNKNOWN | UNKNOWN | UNKNOWN | |
| Prompt actually sent to Arena | UNKNOWN | UNKNOWN | UNKNOWN | Do not infer from delivery time |
| Owner reported that prompt was sent | UNKNOWN | UNKNOWN | UNKNOWN | This records the report time, not the Arena send time |
| Arena acknowledged | UNKNOWN | UNKNOWN | UNKNOWN | |
| Arena execution started | UNKNOWN | UNKNOWN | UNKNOWN | |
| Arena execution ended | UNKNOWN | UNKNOWN | UNKNOWN | |

## Prompt provenance
- **Instruction type:** VERBATIM / SUMMARY / CORRECTION / SCOPE CHANGE
- **Prompt body or summary:**
- **Acceptance criteria:**
- **Stop conditions:**
- **Allowed / forbidden paths:**
- **Expected branch and base SHA:**
- **Supersedes Prompt ID:** NONE / ID
- **Source message / stable reference:**

## Response lifecycle timestamps
| Event | Timestamp (ISO 8601 with offset) | Source | Precision | Notes |
|---|---|---|---|---|
| Response/report created | UNKNOWN | UNKNOWN | UNKNOWN | |
| Response received by coordinator | UNKNOWN | UNKNOWN | UNKNOWN | |
| Evidence uploaded/linked | UNKNOWN | UNKNOWN | UNKNOWN | |

## Arena response
- **Preservation:** VERBATIM / SUMMARY / REFERENCE_ONLY / REDACTED / UNAVAILABLE
- **Full response or faithful summary:**
- **Files/artifacts returned:**
- **Claims made by Arena:**
- **Failures/blockers/limitations reported:**
- **Uncommitted or unpushed work:**

## Independent verification
| Claim | Verification method / command | Result | Evidence reference | Boundary |
|---|---|---|---|---|
| | | NOT RUN | | |

- **Actual branch / base / head:**
- **Commit(s):**
- **PR and current state:**
- **Tests/builds actually run and exit codes:**
- **CI/check status:**
- **Worktree status:** CLEAN / DIRTY / UNKNOWN
- **Verification outcome:** VERIFIED / PARTIAL / NOT VERIFIED / BLOCKED / FAILED

## Decision and handover
- **Coordinator decision:** ACCEPT / CHANGES REQUESTED / REJECT / WAIT / UNKNOWN
- **Reason and evidence:**
- **Owner decision required:** YES / NO; details
- **Next action:**
- **Next owner:**
- **Linked Conversation Event IDs:**
- **Linked Evidence IDs:**

## Integrity
- Distinguish Arena claims from independent verification.
- Preserve prior prompt/response versions.
- Do not invent timestamps, session IDs, or results.
- Never store secrets or raw sensitive payloads.
