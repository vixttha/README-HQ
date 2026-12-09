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

**Limits.** Read-only is not a general sandbox. URI options must be enabled by the driver; do not assert immutability unless the file really cannot change. Preserve WAL state and never remove sidecars to force access. The example is illustrative, not an executed result.

**Result to check.** Open an existing disposable file using the actual driver's read-only option (for URI-aware clients, `file:fixture.db?mode=ro`). Verify a read succeeds and a fixture write fails. Repeat for the documented WAL layout and inspect attached files separately.

**Evidence.** [SQLite URI mode and read-only WAL](https://sqlite.org/uri.html) — Explicit URI read-only mode controls the opened database; [WAL read-only access](https://sqlite.org/wal.html#read_only_databases) has additional sidecar-file or immutability conditions. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [URI mode query parameter](https://www.sqlite.org/uri.html). Read-only mode is explicit and does not automatically carry forward to attached databases. Live reference. This establishes source context only; the target check has not been executed.
