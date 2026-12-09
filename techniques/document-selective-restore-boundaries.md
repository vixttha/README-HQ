<!-- catalog
{
  "title": "Document selective restore boundaries",
  "summary": "Explain which objects are selected and identify required dependencies that may not be included.",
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
  "use_when": "A restore can target particular objects instead of an entire database."
}
-->

# Document selective restore boundaries

**Use when.** A restore can target particular objects instead of an entire database.

**Problem.** A selective restore can omit dependencies or restore objects in a way that does not recreate the intended application.

**Practice.** Explain which objects are selected and identify required dependencies that may not be included.

**Example (illustrative).** A table-only fixture restore identifies its required schema dependencies.

**Limits.** Do not assume a table filter includes all dependencies or subsidiary objects. Partial restore does not sandbox SQL. Do not restore unknown archives or use a production destination. The example is illustrative, not an executed result.

**Result to check.** Use `pg_restore --list fixture.dump` and `pg_restore --file=review.sql fixture.dump` on a trusted synthetic archive. Select a reviewed list including prerequisite schemas, types and required constraints. Restore to an empty isolated fixture with `--exit-on-error`, inspect the expected table, indexes and constraints, and confirm intentional exclusions.

**Evidence.** [PostgreSQL 18 documentation — Options: --list, --use-list and --table; warning](https://www.postgresql.org/docs/18/app-pgrestore.html). Table-only selection does not automatically restore every dependent object; the archive can contain executable SQL. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 pg_restore Description and Warning](https://www.postgresql.org/docs/18/app-pgrestore.html). Selective restore only uses archive contents; partial restores are not a sandbox for untrusted SQL. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
