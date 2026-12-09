<!-- catalog
{
  "title": "Document selective restore boundaries",
  "summary": "Explain which objects are selected and identify required dependencies that may not be included.",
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
  "use_when": "A restore can target particular objects instead of an entire database."
}
-->

# Document selective restore boundaries

**Use when.** A restore can target particular objects instead of an entire database.

**Problem.** A restore can target particular objects instead of an entire database. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain which objects are selected and identify required dependencies that may not be included.

**Example (illustrative).** A table-only fixture restore identifies its required schema dependencies.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Restore the selected objects into a disposable destination and inspect completeness.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
