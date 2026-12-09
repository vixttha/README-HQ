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

**Limits.** Do not infer format from a filename extension. Verify the connection destination, trust the dump source, and avoid cleanup or database creation switches that could target existing state. The example is illustrative, not an executed result.

**Result to check.** Create trusted synthetic dumps using `pg_dump -Fp -f fixture.sql fixture_source` and `pg_dump -Fc -f fixture.dump fixture_source` against an explicitly selected disposable server. Inspect the archive with `pg_restore --list fixture.dump`. Restore to two separate empty fixture databases using `psql -X -v ON_ERROR_STOP=1 -d fixture_plain -f fixture.sql` and `pg_restore --exit-on-error -d fixture_archive fixture.dump`. Compare schema and known row values.

**Evidence.** [PostgreSQL 18 documentation — Description and format options](https://www.postgresql.org/docs/18/app-pgdump.html). Plain SQL requires a SQL client; custom, directory and tar archives use pg_restore. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 pg_dump Description](https://www.postgresql.org/docs/18/app-pgdump.html). Plain SQL is restored through psql; non-plain archives use pg_restore. Versioned documentation, not a commit pin. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
