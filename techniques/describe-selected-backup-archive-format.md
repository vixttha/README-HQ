<!-- catalog
{
  "title": "Describe selected backup archive format",
  "summary": "Identify the format and the matching restore command family instead of using one procedure for every file.",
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
  "use_when": "A backup may be plain SQL or a format handled by a dedicated restore tool."
}
-->

# Describe selected backup archive format

**Use when.** A backup may be plain SQL or a format handled by a dedicated restore tool.

**Problem.** Choosing a restore tool for the wrong archive format can fail even when the backup file is valid.

**Practice.** Identify the format and the matching restore command family instead of using one procedure for every file.

**Example (illustrative).** A custom-format archive uses the appropriate restore tool.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** In a disposable database, export a plain and custom-format fixture, inspect each artifact and restore using the corresponding supported tool.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 pg_dump Description](https://www.postgresql.org/docs/18/app-pgdump.html). Plain SQL is restored through psql; non-plain archives use pg_restore. Versioned documentation, not a commit pin. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
