<!-- catalog
{
  "title": "Document security log event schema",
  "summary": "Name stable event fields and their meaning without exposing secret values or private payloads.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A security log is consumed by operators or tooling."
}
-->

# Document security log event schema

**Use when.** A security log is consumed by operators or tooling.

**Problem.** A security log is consumed by operators or tooling. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name stable event fields and their meaning without exposing secret values or private payloads.

**Example (illustrative).** A test event contains timestamp, event type and a nonsecret actor reference.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Validate a synthetic event against the documented schema.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
