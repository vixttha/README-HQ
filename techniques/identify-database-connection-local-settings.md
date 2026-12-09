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

**Problem.** A connection-local pragma applied to one connection may not affect another connection in the same process.

**Practice.** Name the setting scope and explain where it is applied for each relevant connection.

**Example (illustrative).** A connection enables its documented foreign-key setting on open.

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Inspect the setting on two separately opened test connections.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
