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

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** For the documented backup type, inventory required inputs and recover a disposable database; do not treat logical export as a physical cluster restore.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 Backup and Restore](https://www.postgresql.org/docs/18/backup.html). The guide distinguishes SQL dumps, file-system backups and continuous archiving; each has a different recovery scope. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
