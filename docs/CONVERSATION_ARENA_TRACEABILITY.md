# Conversation and Arena Traceability Protocol

**Status:** Adopted in `main` through PR #25 (squash merge `b51d2c319e528867600d1e87615f876406a7e31d`, 2027-01-02T18:22:18Z). Historical gaps remain UNKNOWN where evidence is unavailable; adoption does not imply automatic background capture or runtime verification.
**Scope:** Project conversation continuity, Arena prompt/response provenance, timestamps, decisions, and evidence. This protocol does not change Stage 1 product scope or OD-01..OD-10.

## 1. Objective

Maintain an auditable chain:

`Conversation event → task/decision → prompt version → owner handoff → actual Arena send → Arena acknowledgement/execution → response received → independent verification → decision/action → GitHub evidence`

A missing link must remain explicitly UNKNOWN. Never infer a timestamp, prompt body, agent response, session ID, test result, or merge state.

## 2. Four linked records

1. **Conversation Event Ledger** — every project-relevant owner/coordinator/agent event across project chats, with exact text when available and a source reference.
2. **Arena Prompt Archive** — each instruction version, its exact body or labelled summary, author, creation/handoff/send timestamps, target agent/task, branch/base, and acceptance criteria.
3. **Arena Exchange Ledger** — one exchange record linking prompt, Arena session, response, evidence, verification, and next decision.
4. **GitHub evidence chain** — PR/commit/file/check references proving what changed and whether it reached `main`.

The existing `ARENA_ACTIVITY_LOG.md`, `ARENA_TASK_LEDGER.md`, `ARENA_ENVIRONMENT_LOG.md`, `ARENA_EVIDENCE_INDEX.md`, and agent profiles remain operational indexes; the new ledgers add event-level traceability rather than replacing them.

## 3. Timestamp model — mandatory

Store timestamps as ISO 8601 with an explicit UTC offset. Keep the original timezone; optionally add a normalized UTC value.

| Field | Meaning | Permitted source |
|---|---|---|
| `prompt_created_at` | When the coordinator authored the prompt in ChatGPT | Conversation message timestamp |
| `prompt_delivered_to_owner_at` | When the prompt was shown to the owner | ChatGPT message timestamp |
| `prompt_sent_to_arena_at` | When the owner actually submitted it to Arena | Arena audit/event timestamp, or explicit owner-reported timestamp |
| `owner_reported_at` | When the owner reported the send event to the coordinator; this is not itself the Arena send time | ChatGPT message timestamp |
| `arena_acknowledged_at` | Arena's acknowledgement/acceptance time | Arena UI/log |
| `execution_started_at` / `execution_ended_at` | Agent execution interval | Arena session report/log |
| `response_created_at` | When the response/report was produced | Arena report metadata/log |
| `response_received_at` | When the coordinator received it | Conversation message timestamp or connector event |
| `github_pushed_at` / `pr_created_at` / `merged_at` | GitHub publication lifecycle | GitHub event/API metadata |

For every timestamp record:
- `timestamp_source`: `ARENA_LOG`, `GITHUB_EVENT`, `CHATGPT_MESSAGE`, `OWNER_REPORTED`, or `UNKNOWN`.
- `timestamp_precision`: `SECOND`, `MINUTE`, `DATE_ONLY`, or `UNKNOWN`.
- `timezone`: explicit offset, or `UNKNOWN`.
- If the owner says "sent now" without a precise time, record the message timestamp under `owner_reported_at` with source `CHATGPT_MESSAGE`; leave `prompt_sent_to_arena_at` UNKNOWN unless the owner explicitly reports a send time. Do not silently treat the message time as the actual Arena submission time.
- If the owner explicitly supplies the actual send time, record it as `prompt_sent_to_arena_at` with source `OWNER_REPORTED` and the precision actually supplied.
- If Arena provides no start/end time, keep those fields UNKNOWN. Git commit times do not prove when an Arena session began or ended.

## 4. What to preserve from conversations

Record each project-relevant message/event that changes or clarifies:
- project goals, scope, owner decisions, constraints, and priorities;
- task assignments, prompt text, corrections, and approvals;
- Arena responses, objections, blockers, failures, and handovers;
- technical findings, proposed fixes, accepted/rejected decisions;
- GitHub commits, PRs, reviews, merges, rollbacks, and verification;
- explicit "not done", NOT RUN, BLOCKED, and UNKNOWN states.

Preservation modes:
- `VERBATIM`: exact message/prompt/response text is available and can be safely stored.
- `SUMMARY`: concise faithful summary; never present it as a transcript.
- `REFERENCE_ONLY`: source is retained by stable URL/file/message reference; content not copied.
- `REDACTED`: sensitive material is omitted or safely redacted.
- `UNAVAILABLE`: conversation/source cannot be retrieved; record the gap, not invented content.

Do not store secrets, credentials, private keys, personal sensitive data, or raw sensitive outputs. For large reports, retain the report in the repository or a stable reference and store its hash/path/commit in the ledger.

## 5. IDs and linkage

Use stable IDs:
- Conversation: `CONV-YYYYMMDD-<short-topic>-NN`
- Event: `EVT-YYYYMMDD-NNNN`
- Task: existing `TASK-...` or `MEM-...`
- Prompt: `PROMPT-<TASK>-<AGENT>-NNN`
- Arena session: exact Arena ID, otherwise `UNKNOWN`
- Response: `RESP-<PROMPT-ID>`
- Decision: existing `OD-xx` for owner decisions; otherwise `DEC-YYYYMMDD-NNN`
- Evidence: existing `EVD-...` / `VER-...` IDs.

One prompt may have multiple response revisions; assign a response revision suffix rather than overwriting. A changed prompt creates a new Prompt ID and points to `supersedes`.

## 6. Exchange status vocabulary

Use the following canonical exchange states consistently in the exchange ledger, session reports, and handovers:
- `DRAFTED`: coordinator authored the prompt; not yet shown to the owner.
- `DELIVERED_TO_OWNER`: prompt was shown to the owner; this does not prove Arena submission.
- `SENT`: actual Arena submission is evidenced by an Arena event/log or explicit owner report.
- `ACKNOWLEDGED`: Arena acknowledgement is evidenced.
- `IN_PROGRESS`: active execution is evidenced by a live Arena signal.
- `RESPONSE_RECEIVED`: a response was received by the coordinator; preserve its source and timestamp precision.
- `RESPONSE_REPORTED`: repository artifacts or a historical summary report an agent response, but the exact original response/receipt event is not retained.
- `CHANGES_REQUESTED_REPORTED`: a change request is reported in an artifact/comment; this is not automatically a formal GitHub review.
- `VERIFIED`: the relevant claims were independently checked against evidence.
- `COMPLETE`: administrative exchange closeout only; it does not imply that every claim passed verification.
- `PARTIAL`, `BLOCKED`, `FAILED`, `WAITING`, `SUPERSEDED`: use with a reason and evidence reference.

`RESPONSE_REPORTED` and `CHANGES_REQUESTED_REPORTED` are historical/reporting states, not proof of exact Arena timestamps or formal review approval. `COMPLETE` is not a synonym for `VERIFIED`.

## 7. Operational workflow

### Before handing a prompt to the owner
1. Read the current project state and check task ownership/allowlist/PR conflicts.
2. Assign Task ID, Prompt ID, Conversation ID, and target agent.
3. Save the exact prompt text as VERBATIM before displaying it; if the exact text is not preserved, label it SUMMARY and state why.
4. Record `prompt_created_at` and `prompt_delivered_to_owner_at` from the message timestamp where available.
5. Include expected branch/base SHA, allowed/forbidden paths, outputs, acceptance criteria, stop conditions, and required final report.
6. State that the owner should report the actual Arena send time if Arena does not expose it.

### When the owner reports that the prompt was sent
1. Record the actual send time only from an Arena timestamp or explicit owner report.
2. Preserve the source and precision. If not supplied, leave `prompt_sent_to_arena_at: UNKNOWN` and record the report time separately as `owner_reported_at`.
3. Record acknowledgement/start times only if Arena provides them.

### When the owner returns an Arena response
1. Preserve the complete response verbatim when supplied and safe; otherwise preserve a faithful SUMMARY plus the source/report attachment.
2. Record received time from the ChatGPT message timestamp; keep Arena's own response-created time separate.
3. Link changed files, commits, PR, test commands, exit codes, logs, and exact result.
4. Independently verify repository changes and checks where possible.
5. Record the coordinator's decision and next owner/action; do not equate agent claims with verified facts.

### At conversation close / handover
1. Add all material project events to the Conversation Event Ledger.
2. Close or update every Arena exchange as COMPLETE, PARTIAL, BLOCKED, FAILED, or WAITING.
3. Update task/activity/evidence/state indexes as appropriate.
4. Add a handover with open questions, missing evidence, next action, and next owner.
5. State clearly which updates are in a branch/PR versus merged in `main`.

## 8. Minimal owner interaction

The owner should not need to design the schema or formulate technical prompts. The coordinator provides a ready-to-send Arena instruction and a short tracking line.

If Arena does not expose timestamps, after sending the prompt the owner can reply:
`SENT: PROMPT-ID | YYYY-MM-DD HH:mm[:ss] ±HH:MM`

When returning a response, the owner should include the Arena session/report and, if visible, its creation/completion timestamps. If the exact send time is unknown, simply say so; the record will preserve UNKNOWN.

## 9. Historical backfill policy

- Backfill only from available conversation content, Arena reports, GitHub PR bodies/comments, commits, and files.
- Label each historical prompt/response as VERBATIM, SUMMARY, or REFERENCE_ONLY.
- A PR description is evidence of what was reported in that PR; it is not proof of the original prompt wording.
- If only a date is known, use DATE_ONLY. If only the date and not the time are available, do not infer a time.
- Never manufacture a session ID, send/receive timestamp, or missing response.
- Preserve historical gaps explicitly and improve completeness prospectively.

## 10. Integrity and review

- Append-only event history: corrections are new events with `corrects_event_id`; do not erase historical records.
- Separate owner instruction, coordinator prompt, Arena response, and independent verification.
- Preserve failures and rejected proposals.
- Never mark an exchange VERIFIED solely because an agent says it passed.
- Owner decisions OD-01..OD-10 remain unchanged and authoritative.
- A PR is proposed, a merge is accepted into main, and a test is executed only when its evidence exists.

## 11. Current known limitations

- Arena is operated by the owner as the bridge: the coordinator drafts and tracks prompts, the owner submits them, and the owner returns Arena outputs.
- ChatGPT does not have direct visibility into the owner's Arena send action or hidden Arena session timestamps. Exact send/start times must come from Arena or an explicit owner report.
- Cross-chat history is not automatically written to GitHub in the background. At each project session, retrieve available prior context and record project-relevant events; if a prior chat is unavailable, request its export/content rather than inventing it.
- The protocol cannot retroactively reconstruct historical prompt text or timestamps that were never retained.

## 12. Related ledgers and templates

- `reports/arena-operations/CONVERSATION_EVENT_LEDGER.md`
- `reports/arena-operations/ARENA_EXCHANGE_LEDGER.md`
- `reports/arena-operations/ARENA_PROMPT_ARCHIVE.md`
- `reports/arena-operations/templates/ARENA_EXCHANGE_RECORD.md`

