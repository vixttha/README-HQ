<!-- catalog
{
  "title": "Document database maintenance side effects",
  "summary": "State what it modifies, expected access requirements and when it is appropriate.",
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
  "use_when": "A maintenance command changes physical storage or statistics."
}
-->

# Document database maintenance side effects

**Use when.** A maintenance command changes physical storage or statistics.

**Problem.** A maintenance operation can rewrite files, change disk usage or require exclusive access, surprising an active application.

**Practice.** State what it modifies, expected access requirements and when it is appropriate.

**Example (illustrative).** A compaction operation changes the database's physical representation without a promised logical change.

**Limits.** Never compact the live database as a documentation check. Verify free space, transaction state and backup/recovery arrangements before maintenance. The example is illustrative, not an executed result.

**Result to check.** On a disposable copy, record file size, required logical rows and stable identifiers; run the documented maintenance command outside an open transaction, then repeat the same queries and integrity check. Record any ROWID changes and maintenance failure.

**Evidence.** [SQLite VACUUM: description and operation](https://sqlite.org/lang_vacuum.html) — VACUUM rebuilds physical storage and may change ROWIDs for tables without an explicit integer primary key; it needs appropriate write access and spare space. Live reference reviewed; target execution and README adoption remain unverified.
