<!-- catalog
{
  "title": "Document ORM session ownership per operation",
  "summary": "Show the lifecycle boundary and which function or context owns the session.",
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
  "use_when": "Application code uses SQLAlchemy sessions."
}
-->

# Document ORM session ownership per operation

**Use when.** Application code uses SQLAlchemy sessions.

**Problem.** Readers reuse one session across unrelated concurrent operations.

**Practice.** Show the lifecycle boundary and which function or context owns the session.

**Example (illustrative).** Each request obtains and closes its own session.

**Limits.** Use a disposable database and actual ORM version/session configuration. Flush, commit, expiration and detachment are distinct; never infer durable persistence from an assigned identifier. The example is illustrative, not an executed result.

**Result to check.** Exercise two independent request lifecycles and inspect resource cleanup.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
