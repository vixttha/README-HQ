<!-- catalog
{
  "title": "Explain restore destination version isolation",
  "summary": "Name the destination version and configuration separately from the source to prevent accidental production replacement.",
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
  "use_when": "A backup is restored into a separate database environment."
}
-->

# Explain restore destination version isolation

**Use when.** A backup is restored into a separate database environment.

**Problem.** A backup is restored into a separate database environment. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the destination version and configuration separately from the source to prevent accidental production replacement.

**Example (illustrative).** A rehearsal restores to a dedicated local test cluster.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Confirm the destination identity before restoration and inspect restored fixture data.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
