<!-- catalog
{
  "title": "Explain backup consistency scope",
  "summary": "Describe the documented consistency boundary and which external files or services are outside it.",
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
  "use_when": "A backup is captured while other operations may occur."
}
-->

# Explain backup consistency scope

**Use when.** A backup is captured while other operations may occur.

**Problem.** An inconsistent backup can contain mutually incompatible data even if every individual exported file is readable.

**Practice.** Describe the documented consistency boundary and which external files or services are outside it.

**Example (illustrative).** A database snapshot does not automatically include external uploads.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Restore a small synthetic database with related rows and verify its declared consistency scope; inspect external dependencies separately.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 pg_dump Description](https://www.postgresql.org/docs/18/app-pgdump.html). The guide describes consistent exports within one database, not universal consistency across independent services. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
