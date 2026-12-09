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

**Problem.** An application queries more than one database file. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify how auxiliary databases are attached, their names and whether they share transaction guarantees.

**Example (illustrative).** An inspection query uses an explicitly named attached fixture database.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the connection's database list and perform a harmless fixture query.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
