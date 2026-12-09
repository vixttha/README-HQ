<!-- catalog
{
  "title": "Distinguish logical dump from physical backup",
  "summary": "Explain the recoverable scope and supported restoration route for each actual backup type.",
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
  "use_when": "A database offers multiple backup methods."
}
-->

# Distinguish logical dump from physical backup

**Use when.** A database offers multiple backup methods.

**Problem.** A logical export and a physical cluster backup preserve different state and require different restoration procedures.

**Practice.** Explain the recoverable scope and supported restoration route for each actual backup type.

**Example (illustrative).** A logical dump restores selected database objects, unlike a physical cluster backup.

**Limits.** Do not copy a running data directory as an ordinary filesystem backup. Physical restore requires compatible server and storage arrangements; a logical export cannot be used as a WAL replay base. The example is illustrative, not an executed result.

**Result to check.** Inventory the fixture's backup type, database or cluster scope, source major version, required tablespaces and log inputs. Restore using the corresponding documented method in a separately provisioned fixture environment. Compare known data and required cluster objects; report what is outside the method's scope.

**Evidence.** [PostgreSQL 18 documentation — Chapter 25 backup approaches](https://www.postgresql.org/docs/18/backup.html). SQL export, filesystem backup and continuous archiving are different recovery mechanisms. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 Backup and Restore](https://www.postgresql.org/docs/18/backup.html). The guide distinguishes SQL dumps, file-system backups and continuous archiving; each has a different recovery scope. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
