<!-- catalog
{
  "title": "Document detached object access boundary",
  "summary": "Name which values are loaded before detachment and the supported access route.",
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
  "use_when": "Objects outlive their database session."
}
-->

# Document detached object access boundary

**Use when.** Objects outlive their database session.

**Problem.** Lazy relationship access may fail outside the supported context.

**Practice.** Name which values are loaded before detachment and the supported access route.

**Example (illustrative).** A response includes preloaded items rather than accessing them after teardown.

**Limits.** Use a disposable database and actual ORM version/session configuration. Flush, commit, expiration and detachment are distinct; never infer durable persistence from an assigned identifier. The example is illustrative, not an executed result.

**Result to check.** Close the session and exercise the documented response.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
