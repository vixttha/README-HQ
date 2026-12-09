<!-- catalog
{
  "title": "Document log rotation and active file identity",
  "summary": "Explain which file is active and how historical segments can be found through the supported route.",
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
  "use_when": "A logging system rotates files during operation."
}
-->

# Document log rotation and active file identity

**Use when.** A logging system rotates files during operation.

**Problem.** A logging system rotates files during operation. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain which file is active and how historical segments can be found through the supported route.

**Example (illustrative).** A fixture log moves to a rotated segment after the configured threshold.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Generate controlled test events and inspect the active and rotated segments.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
