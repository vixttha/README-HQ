<!-- catalog
{
  "title": "Document database read-only opening behavior",
  "summary": "Explain the actual read-only mode and any associated file access requirements.",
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
  "use_when": "A tool opens an existing database for inspection."
}
-->

# Document database read-only opening behavior

**Use when.** A tool opens an existing database for inspection.

**Problem.** An ostensibly read-only opening may still require environmental prerequisites or fail when state files are unavailable.

**Practice.** Explain the actual read-only mode and any associated file access requirements.

**Example (illustrative).** A diagnostic opens a fixture without requesting schema changes.

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Compare the fixture's stored data before and after the documented read-only operation.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
