<!-- catalog
{
  "title": "Explain backup consistency scope",
  "summary": "Describe the documented consistency boundary and which external files or services are outside it.",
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
  "use_when": "A backup is captured while other operations may occur."
}
-->

# Explain backup consistency scope

**Use when.** A backup is captured while other operations may occur.

**Problem.** A backup is captured while other operations may occur. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe the documented consistency boundary and which external files or services are outside it.

**Example (illustrative).** A database snapshot does not automatically include external uploads.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the backup scope with all application state locations.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
