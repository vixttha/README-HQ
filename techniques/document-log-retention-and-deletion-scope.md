<!-- catalog
{
  "title": "Document log retention and deletion scope",
  "summary": "Name the actual retention and deletion scope, separately from backups or external collectors.",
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
  "use_when": "Operational logs are kept for a configured duration."
}
-->

# Document log retention and deletion scope

**Use when.** Operational logs are kept for a configured duration.

**Problem.** Operational logs are kept for a configured duration. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual retention and deletion scope, separately from backups or external collectors.

**Example (illustrative).** A local diagnostic log expires under one policy while a separate archive has its own policy.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect configured retention and disposable retained files.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
