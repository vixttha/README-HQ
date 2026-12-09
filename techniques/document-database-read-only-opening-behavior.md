<!-- catalog
{
  "title": "Document database read-only opening behavior",
  "summary": "Explain the actual read-only mode and any associated file access requirements.",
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
  "use_when": "A tool opens an existing database for inspection."
}
-->

# Document database read-only opening behavior

**Use when.** A tool opens an existing database for inspection.

**Problem.** A tool opens an existing database for inspection. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the actual read-only mode and any associated file access requirements.

**Example (illustrative).** A diagnostic opens a fixture without requesting schema changes.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the fixture's stored data before and after the documented read-only operation.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
