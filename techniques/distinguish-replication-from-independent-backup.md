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

**Problem.** A replica can reproduce an accidental deletion, so replication alone does not establish a recoverable historical copy.

**Practice.** Explain why replicated changes are not automatically a retained independent historical restore point.

**Example (illustrative).** A replica may receive a source deletion; a separately retained backup has a different purpose.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Inspect documented backup retention independently of replication status.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
