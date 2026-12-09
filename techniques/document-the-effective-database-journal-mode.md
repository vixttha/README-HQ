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

**Result to check.** Request the documented mode on a disposable database, read back the actual mode and repeat on a fresh connection.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PRAGMA journal_mode](https://www.sqlite.org/pragma.html#pragma_journal_mode). The returned effective mode can differ from a requested setting; some modes are not supported in every context. Live reference. This establishes source context only; the target check has not been executed.
