<!-- catalog
{
  "title": "Describe selected backup archive format",
  "summary": "Identify the format and the matching restore command family instead of using one procedure for every file.",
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
  "use_when": "A backup may be plain SQL or a format handled by a dedicated restore tool."
}
-->

# Describe selected backup archive format

**Use when.** A backup may be plain SQL or a format handled by a dedicated restore tool.

**Problem.** A backup may be plain SQL or a format handled by a dedicated restore tool. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the format and the matching restore command family instead of using one procedure for every file.

**Example (illustrative).** A custom-format archive uses the appropriate restore tool.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the artifact format and restore it to a temporary database.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
