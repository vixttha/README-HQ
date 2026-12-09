<!-- catalog
{
  "title": "Document transaction rollback after failed flush",
  "summary": "Show the required rollback or session disposal before a new unit of work.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "orm-sessions",
    "research-expansion",
    "expansion-v014",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A database constraint violation occurs during an ORM write."
}
-->

# Document transaction rollback after failed flush

**Use when.** A database constraint violation occurs during an ORM write.

**Problem.** A reader tries to reuse the failed transaction without recovery.

**Practice.** Show the required rollback or session disposal before a new unit of work.

**Example (illustrative).** After a duplicate-key fixture fails, roll back before retrying a corrected record.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Trigger the harmless fixture failure and verify the next transaction succeeds.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
