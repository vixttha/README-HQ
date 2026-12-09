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

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Attach a disposable second database, inspect names and settings and verify the documented transaction scope without claiming a crash guarantee from ordinary commit success.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [ATTACH Overview](https://www.sqlite.org/lang_attach.html). Atomicity across attached files has conditions; WAL or an in-memory main database changes cross-file crash guarantees. Live reference. This establishes source context only; the target check has not been executed.
