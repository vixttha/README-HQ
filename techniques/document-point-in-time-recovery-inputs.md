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

**Limits.** Do not initiate PITR on a live cluster for a documentation example. Retain required WAL and timeline history, verify server compatibility, and use an explicitly specified recovery target; archived files alone do not demonstrate a successful restore. The example is illustrative, not an executed result.

**Result to check.** In an isolated cluster, record the base backup identity, required WAL range/timeline and a synthetic transaction marker before and after the chosen recovery target. Restore to a separate cluster, verify recovery reached the intended target and compare both marker states. Record unavailable WAL and failed target attainment rather than reporting a successful recovery.

**Evidence.** [PostgreSQL 18 documentation — Overview and recovery procedure](https://www.postgresql.org/docs/18/continuous-archiving.html). Recovery requires a suitable base backup plus an uninterrupted applicable WAL sequence; target selection bounds replay. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 continuous WAL and base backup](https://www.postgresql.org/docs/18/continuous-archiving.html). A continuous required WAL sequence and a compatible base backup are prerequisites; a missing segment can prevent recovery. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
