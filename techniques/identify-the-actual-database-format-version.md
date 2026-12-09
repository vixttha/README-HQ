<!-- catalog
{
  "title": "Identify the actual database format version",
  "summary": "Name the stored version field and where it is read; distinguish schema format from database engine version.",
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
  "use_when": "An application's persisted format evolves independently of its source release."
}
-->

# Identify the actual database format version

**Use when.** An application's persisted format evolves independently of its source release.

**Problem.** An application's persisted format evolves independently of its source release. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the stored version field and where it is read; distinguish schema format from database engine version.

**Example (illustrative).** An application records its migration version separately from SQLite's version.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a fixture and compare both version identifiers.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
