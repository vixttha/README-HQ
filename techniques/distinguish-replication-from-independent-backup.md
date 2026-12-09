<!-- catalog
{
  "title": "Distinguish replication from independent backup",
  "summary": "Explain why replicated changes are not automatically a retained independent historical restore point.",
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
  "use_when": "A database copies changes to another system."
}
-->

# Distinguish replication from independent backup

**Use when.** A database copies changes to another system.

**Problem.** A database copies changes to another system. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain why replicated changes are not automatically a retained independent historical restore point.

**Example (illustrative).** A replica may receive a source deletion; a separately retained backup has a different purpose.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect documented backup retention independently of replication status.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
