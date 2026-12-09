<!-- catalog
{
  "title": "Document point-in-time recovery inputs",
  "summary": "Name required artifact classes and how the recovery target is specified in the supported procedure.",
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
  "use_when": "A recovery process relies on a base backup and retained logs."
}
-->

# Document point-in-time recovery inputs

**Use when.** A recovery process relies on a base backup and retained logs.

**Problem.** A recovery process relies on a base backup and retained logs. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name required artifact classes and how the recovery target is specified in the supported procedure.

**Example (illustrative).** A test recovery identifies its base backup and applicable log sequence.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Recover a disposable test instance to the declared target and inspect its state.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
