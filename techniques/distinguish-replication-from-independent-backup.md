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

**Result to check.** In an isolated fixture, compare a replicated change with an independently retained earlier restore point and confirm the expected historical state.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 continuous archiving](https://www.postgresql.org/docs/18/continuous-archiving.html). Warm standby and retained point-in-time recovery are separate outcomes; a current replica alone is not a historical restore witness. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
