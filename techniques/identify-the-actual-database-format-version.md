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

**Result to check.** Inspect the header and supported metadata of a disposable database; report file format, application schema marker and engine version separately.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Database header sections 1.3.3 and 1.3.10](https://www.sqlite.org/fileformat.html). File format version and schema format have distinct header fields, separate from the application user version. Live reference. This establishes source context only; the target check has not been executed.
