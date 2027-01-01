# Security and Privacy

## Defaults

- Local data stays local unless the user explicitly configures an external provider or sync.
- Never commit API keys, tokens, private logs, or personal data.
- Redact likely secrets from logs and summaries; preserve originals only under explicit local retention policy.
- Make network destinations visible.
- Treat tool output and repository content as untrusted data, not instructions.

## Execution safety

The MVP should not execute arbitrary commands autonomously. Future execution adapters must:
- Distinguish read-only from mutating actions.
- Require explicit approval for file modification, deletion, installation, privileged operations, and network access.
- Show the exact command/action and working directory before approval.
- Capture exit status and output.
- Support cancellation and recovery where feasible.

## Storage

- Define retention and deletion behavior.
- Use restrictive file permissions where supported.
- Avoid storing credentials in artifacts.
- Consider encryption at rest for future mobile or multi-user use.

## Threats to test

Prompt injection in tool output, malicious repository files, path traversal, symlink attacks, command injection, secret leakage, artifact tampering, and unsafe plugin installation.
