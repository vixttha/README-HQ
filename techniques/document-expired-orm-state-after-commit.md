<!-- catalog
{
  "title": "Document expired ORM state after commit",
  "summary": "Explain the selected expiration configuration and how consumers receive stable values.",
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
  "use_when": "An application passes ORM objects across transaction boundaries."
}
-->

# Document expired ORM state after commit

**Use when.** An application passes ORM objects across transaction boundaries.

**Problem.** Accessing an attribute may trigger unexpected database access.

**Practice.** Explain the selected expiration configuration and how consumers receive stable values.

**Example (illustrative).** Convert a result to a data object before closing the session when needed.

**Limits.** Use a disposable database and actual ORM version/session configuration. Flush, commit, expiration and detachment are distinct; never infer durable persistence from an assigned identifier. The example is illustrative, not an executed result.

**Result to check.** Read the documented result after the session is closed.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
