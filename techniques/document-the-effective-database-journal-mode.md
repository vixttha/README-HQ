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

**Problem.** Different journal modes have different concurrency and artifact behavior; assumptions based on one mode can mislead recovery.

**Practice.** State the effective mode reported by the database rather than treating requested configuration as proof.

**Example (illustrative).** A fixture reports WAL mode only after querying its effective setting.

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Inspect the actual journal mode in the disposable database.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
