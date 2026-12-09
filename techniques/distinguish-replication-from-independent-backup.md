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

**Limits.** Never induce a deletion in real data. A standby is not evidence of an independently retained backup, and delayed replication is not a substitute for a defined recovery policy. The example is illustrative, not an executed result.

**Result to check.** In an isolated fixture, save an independent restore point before deleting a synthetic row, confirm the deletion reaches the replica, then recover the retained backup into a third destination and check that the historical row exists. Record backup retention and the recovered point separately from replication lag.

**Evidence.** [PostgreSQL 18 documentation — Overview: log replay, PITR and standby](https://www.postgresql.org/docs/18/continuous-archiving.html). A historical restore point depends on retained recovery inputs, not merely an up-to-date standby. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 continuous archiving](https://www.postgresql.org/docs/18/continuous-archiving.html). Warm standby and retained point-in-time recovery are separate outcomes; a current replica alone is not a historical restore witness. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
