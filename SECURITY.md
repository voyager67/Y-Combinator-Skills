# Security policy

## Reporting a vulnerability

Please do not file public issues containing exploit details or secrets. Use
GitHub's private vulnerability reporting for this repository when enabled, or
contact the repository maintainer through the contact method published on the
repository profile. Include affected version/commit, impact, reproduction
steps, and a safe proof of concept.

## Security boundaries

- API keys are read from environment variables and are never included in
  trace events or run-state files.
- Trace events store execution metadata and content hashes, not raw prompts,
  raw media, authorization headers, or raw provider responses.
- Run-state and trace files are created with owner-only permissions where the
  platform supports POSIX file modes.
- The orchestrator does not execute model-generated shell commands, use model
  tool calls, or grant agents filesystem/network access.
- File inputs are explicitly supplied by the CLI caller, size-limited, and
  converted into typed content parts. The runtime does not recursively scan a
  user's home directory or repository.
- Provider adapters make outbound requests only to their configured provider
  endpoint. Custom endpoints must be explicitly configured by the operator.
- Retries are bounded. Agent count, output limits, token estimates, and call
  counts are budgeted.

## Operator guidance

Use dedicated API keys with the minimum provider permissions available. Do not
put credentials in prompts, startup documents, examples, shell history, or
checked-in `.env` files. Treat generated founder, hiring, legal, and financial
outputs as drafts requiring human review. Do not submit confidential customer
or employee material to a hosted model without appropriate authorization and
provider data-handling review.
