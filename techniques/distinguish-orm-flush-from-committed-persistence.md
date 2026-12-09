<!-- catalog
{
  "title": "Distinguish ORM flush from committed persistence",
  "summary": "Explain the difference between sending statements and committing the transaction.",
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
  "use_when": "An ORM synchronizes pending changes before transaction commit."
}
-->

# Distinguish ORM flush from committed persistence

**Use when.** An ORM synchronizes pending changes before transaction commit.

**Problem.** Readers assume a generated identifier proves durable data.

**Practice.** Explain the difference between sending statements and committing the transaction.

**Example (illustrative).** A flushed new record has an ID but can still be rolled back.

**Limits.** Use a disposable database and actual ORM version/session configuration. Flush, commit, expiration and detachment are distinct; never infer durable persistence from an assigned identifier. The example is illustrative, not an executed result.

**Result to check.** Inspect a separate transaction after commit and after rollback.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
