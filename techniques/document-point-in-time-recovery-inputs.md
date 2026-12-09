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

**Problem.** A recovery cannot reach a requested point in time if the required base backup or log sequence is missing.

**Practice.** Name required artifact classes and how the recovery target is specified in the supported procedure.

**Example (illustrative).** A test recovery identifies its base backup and applicable log sequence.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** On a disposable cluster, select a known synthetic transaction time and verify a restore from the specified base backup and required archived logs reaches the expected state.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 continuous WAL and base backup](https://www.postgresql.org/docs/18/continuous-archiving.html). A continuous required WAL sequence and a compatible base backup are prerequisites; a missing segment can prevent recovery. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
