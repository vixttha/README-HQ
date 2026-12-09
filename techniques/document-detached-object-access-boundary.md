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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Close the session and exercise the documented response.

**Evidence.** [Primary research lead](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
