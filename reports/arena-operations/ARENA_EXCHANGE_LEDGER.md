# Arena Exchange Ledger — OpenAgent-Efficiency

This ledger connects each coordinator prompt with the owner's Arena handoff, the Arena response, verification, and the next decision. Append new rows/records; do not overwrite history.

## Status vocabulary
- `DRAFTED`: coordinator prepared the prompt.
- `DELIVERED_TO_OWNER`: prompt was displayed to the owner.
- `SENT`: actual submission to Arena is evidenced by an Arena event/log or explicit owner report.
- `ACKNOWLEDGED`: Arena acknowledged the prompt.
- `IN_PROGRESS`: execution is evidenced as active.
- `RESPONSE_RECEIVED`: response returned to the coordinator.
- `RESPONSE_REPORTED`: repository artifact or historical summary reports a response, but the exact original response/receipt event is unavailable.
- `CHANGES_REQUESTED_REPORTED`: a change request is reported in an artifact/comment; this does not establish a formal GitHub review.
- `VERIFIED`: relevant claims independently checked against evidence.
- `COMPLETE`: administrative closeout only; not equivalent to VERIFIED.
- `PARTIAL`, `BLOCKED`, `FAILED`, `WAITING`, `SUPERSEDED`: preserve the reason and evidence.

## Historical exchange index

The canonical status vocabulary is defined in `docs/CONVERSATION_ARENA_TRACEABILITY.md` §6.

| Exchange ID | Agent / Task | Prompt ID | Arena Session | Prompt sent time | Response received time | Current recorded outcome | Evidence |
|---|---|---|---|---|---|---|---|
| XCHG-HIST-A1-001 | A1 / TASK-001 | PROMPT-HIST-A1-001 | UNKNOWN | UNKNOWN | UNKNOWN | RESPONSE_REPORTED; exact prompt/response transcript unavailable; PR #2 remains open/unmerged | PR #2; A1 report/spec/traceability files |
| XCHG-HIST-A2-001 | A2 / TASK-002 | PROMPT-HIST-A2-001 | UNKNOWN | UNKNOWN | UNKNOWN | RESPONSE_REPORTED; dependency research reported; PR #3 remains open/unmerged | PR #3; A2 ecosystem/dependency reports |
| XCHG-HIST-A3-001 | A3 / TASK-003 | PROMPT-HIST-A3-001 | UNKNOWN | UNKNOWN | UNKNOWN | RESPONSE_REPORTED; reconnaissance and architecture reports; PR #4 remains open/unmerged | PR #4; A3 reports |
| XCHG-HIST-A4-001 | A4 / TASK-004 | PROMPT-HIST-A4-001 | UNKNOWN | UNKNOWN | UNKNOWN | RESPONSE_REPORTED; test/benchmark strategy only, no product tests executed; PR #5 remains open/unmerged | PR #5; A4 strategy report |
| XCHG-HIST-A5-001 | A5 / TASK-005 | PROMPT-HIST-A5-001 | UNKNOWN | UNKNOWN | UNKNOWN | RESPONSE_REPORTED; foundational security/privacy review; PR #6 remains open/unmerged | PR #6; A5 report |
| XCHG-HIST-A5-REVIEW-001 | A5 / TASK-A5-STAGE1-REVIEW | PROMPT-HIST-A5-REVIEW-001 | UNKNOWN | UNKNOWN | UNKNOWN | CHANGES_REQUESTED_REPORTED; 3 BLOCKER / 6 HIGH / 7 MEDIUM / 1 LOW; findings AF-01..AF-17 remain OPEN pending evidence | PR #6 issue comment 8290555773 |

**Historical limitation:** The rows above are reconstructed only as summaries from repository artifacts. They do not establish exact Arena submission or response times, nor do they contain the original prompt or complete response text.

## Live exchange records
Create one full record per prompt/response pair using `templates/ARENA_EXCHANGE_RECORD.md`. Keep prompt revisions and response revisions separate. Link every record to the conversation event and GitHub evidence IDs.


## Adoption status — 2027-01-02
This ledger and its status vocabulary were merged into `main` through PR #25 (squash commit `b51d2c319e528867600d1e87615f876406a7e31d`) after explicit owner authorization. This does not retroactively fill unknown timestamps or prove automatic Arena runtime capture.
