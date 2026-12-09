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

**Result to check.** Open a disposable database in read-only mode, run a harmless read and confirm an attempted fixture write is rejected; inspect separately attached database mode.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [URI mode query parameter](https://www.sqlite.org/uri.html). Read-only mode is explicit and does not automatically carry forward to attached databases. Live reference. This establishes source context only; the target check has not been executed.
