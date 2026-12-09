<!-- catalog
{
  "title": "Document backup restoration role requirements",
  "summary": "State the actual required role and explain whether ownership restoration is applicable.",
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
  "use_when": "A restore creates objects with ownership or privilege requirements."
}
-->

# Document backup restoration role requirements

**Use when.** A restore creates objects with ownership or privilege requirements.

**Problem.** A restore can fail or produce incorrect ownership when the required database roles are absent.

**Practice.** State the actual required role and explain whether ownership restoration is applicable.

**Example (illustrative).** A cluster-level restore needs authorized privileges not required by a read-only inspection.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Restore a trusted synthetic dump into a disposable database using the documented roles; compare ownership and granted permissions with expected values.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 SQL dump and restore](https://www.postgresql.org/docs/18/backup-dump.html). Dump and restore permissions differ; verify role ownership and grants rather than defaulting to elevated access. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
