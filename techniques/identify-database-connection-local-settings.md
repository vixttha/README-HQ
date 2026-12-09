<!-- catalog
{
  "title": "Identify database connection-local settings",
  "summary": "Name the setting scope and explain where it is applied for each relevant connection.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "sqlite",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Some database settings apply per connection."
}
-->

# Identify database connection-local settings

**Use when.** Some database settings apply per connection.

**Problem.** Some database settings apply per connection. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the setting scope and explain where it is applied for each relevant connection.

**Example (illustrative).** A connection enables its documented foreign-key setting on open.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the setting on two separately opened test connections.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
