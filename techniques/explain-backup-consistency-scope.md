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

**Limits.** A single-database snapshot is not a system-wide atomic backup. External files and independently captured databases require their own consistency plan. Do not infer application invariants merely from readable output. The example is illustrative, not an executed result.

**Result to check.** Use an isolated fixture with related rows and a synthetic external file identifier. Restore the database dump and check its relational invariants; independently inventory the matching external file revision and any separately captured databases. Report uncovered resources rather than claiming deployment-wide consistency.

**Evidence.** [PostgreSQL 18 documentation — Description: consistent single-database dump](https://www.postgresql.org/docs/18/app-pgdump.html). A consistent database dump does not establish a common snapshot with other databases, object stores or independent services. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 pg_dump Description](https://www.postgresql.org/docs/18/app-pgdump.html). The guide describes consistent exports within one database, not universal consistency across independent services. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
