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

**Limits.** Do not write header fields directly or confuse `schema_version` (internal schema-change counter) with an application migration version. The example is illustrative, not an executed result.

**Result to check.** Read `PRAGMA user_version` and `SELECT sqlite_version()` from a disposable database, and inspect the file-header read/write and schema-format fields using the documented layout. Compare the application marker with its migration policy; report unset markers as such.

**Evidence.** [SQLite file format and application version](https://www.sqlite.org/fileformat.html) — Header format fields differ from the application's [user_version](https://www.sqlite.org/pragma.html#pragma_user_version), which SQLite leaves to application policy. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [Database header sections 1.3.3 and 1.3.10](https://www.sqlite.org/fileformat.html). File format version and schema format have distinct header fields, separate from the application user version. Live reference. This establishes source context only; the target check has not been executed.
