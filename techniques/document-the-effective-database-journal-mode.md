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

**Limits.** Do not change a production journal mode for a documentation demonstration. Use a closed fixture copy and document the relevant storage, concurrency and engine prerequisites. The example is illustrative, not an executed result.

**Result to check.** Use a disposable file-backed database and record the result of `PRAGMA main.journal_mode=WAL`, then query `PRAGMA main.journal_mode` on the same connection and on a fresh connection. Record a declined change rather than reporting the requested mode as effective.

**Evidence.** [SQLite journal_mode](https://www.sqlite.org/pragma.html#pragma_journal_mode) — A mode request returns the resulting mode, and a change is restricted by database type and transaction state. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PRAGMA journal_mode](https://www.sqlite.org/pragma.html#pragma_journal_mode). The returned effective mode can differ from a requested setting; some modes are not supported in every context. Live reference. This establishes source context only; the target check has not been executed.
