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

**Problem.** An application schema version, database file format and engine version can be confused despite serving different compatibility purposes.

**Practice.** Name the stored version field and where it is read; distinguish schema format from database engine version.

**Example (illustrative).** An application records its migration version separately from SQLite's version.

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Inspect a fixture and compare both version identifiers.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
