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

**Result to check.** Inspect the connection's database list and perform a harmless fixture query.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
