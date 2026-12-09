<!-- catalog
{
  "title": "Document the effective database journal mode",
  "summary": "State the effective mode reported by the database rather than treating requested configuration as proof.",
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
  "use_when": "A database configuration requests a journal mode."
}
-->

# Document the effective database journal mode

**Use when.** A database configuration requests a journal mode.

**Problem.** A database configuration requests a journal mode. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the effective mode reported by the database rather than treating requested configuration as proof.

**Example (illustrative).** A fixture reports WAL mode only after querying its effective setting.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the actual journal mode in the disposable database.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
