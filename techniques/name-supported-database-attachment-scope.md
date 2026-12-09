<!-- catalog
{
  "title": "Name supported database attachment scope",
  "summary": "Identify how auxiliary databases are attached, their names and whether they share transaction guarantees.",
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
  "use_when": "An application queries more than one database file."
}
-->

# Name supported database attachment scope

**Use when.** An application queries more than one database file.

**Problem.** An attached database is not automatically available to every independent connection or process.

**Practice.** Identify how auxiliary databases are attached, their names and whether they share transaction guarantees.

**Example (illustrative).** An inspection query uses an explicitly named attached fixture database.

**Limits.** Document file permissions, schema names and connection lifetime. Do not attach arbitrary untrusted paths or promise cross-file crash atomicity based on successful ordinary transactions. The example is illustrative, not an executed result.

**Result to check.** Attach an authorized disposable second file under a documented schema name, query `PRAGMA database_list` and each schema's journal mode, and verify a second connection does not automatically see the attachment. Compare a deliberate rollback of fixture writes in both files; do not present rollback success as a power-loss test.

**Evidence.** [SQLite ATTACH database overview](https://sqlite.org/lang_attach.html) — Attachment is connection-scoped. Cross-file crash atomicity has conditions; an in-memory main database or WAL mode prevents a blanket guarantee across the attached set. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [ATTACH Overview](https://www.sqlite.org/lang_attach.html). Atomicity across attached files has conditions; WAL or an in-memory main database changes cross-file crash guarantees. Live reference. This establishes source context only; the target check has not been executed.
