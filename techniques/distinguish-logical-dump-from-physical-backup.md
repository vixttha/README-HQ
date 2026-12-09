<!-- catalog
{
  "title": "Distinguish logical dump from physical backup",
  "summary": "Explain the recoverable scope and supported restoration route for each actual backup type.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "postgresql",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A database offers multiple backup methods."
}
-->

# Distinguish logical dump from physical backup

**Use when.** A database offers multiple backup methods.

**Problem.** A database offers multiple backup methods. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the recoverable scope and supported restoration route for each actual backup type.

**Example (illustrative).** A logical dump restores selected database objects, unlike a physical cluster backup.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Restore a disposable fixture using the matching procedure.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
