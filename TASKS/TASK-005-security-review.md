# TASK-005 — Security and privacy design review

- Agent: A5 — Independent reviewer & integration shepherd
- Status: APPROVED FOR DISCOVERY
- Base: latest `main`; work on a unique A5 branch
- Allowed write path: `reports/discovery/A5-security-review.md` only
- Forbidden: product source code, other reports, `main`, repository settings/secrets

## Objective
Independently review the current project documents and the proposed five-agent workflow for security, privacy, user control, and supply-chain risks. This is a design review, not a certification.

## Deliverables
Create `reports/discovery/A5-security-review.md` containing:
1. Assets and data flows that the proposed MVP may handle.
2. Threats involving sensitive tool output, secrets, local storage, logs, external model providers, and retrieval.
3. Risks introduced by multiple coding agents and repository access.
4. Least-privilege recommendations and approval gates.
5. Severity, likelihood, evidence/source, and mitigations for each finding.
6. Explicit limitations and questions requiring owner decisions.

## Acceptance criteria
- Findings are tied to repository evidence or clearly labelled as potential risks.
- No security certification or unsupported assurance.
- No changes to code, settings, secrets, or other agents' files.

## Verification
V0: independent document review. No penetration test or runtime security test is implied.
