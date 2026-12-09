<!-- catalog
{
  "title": "Identify database connection-local settings",
  "summary": "Name the setting scope and explain where it is applied for each relevant connection.",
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
  "use_when": "Some database settings apply per connection."
}
-->

# Identify database connection-local settings

**Use when.** Some database settings apply per connection.

**Problem.** A connection-local pragma applied to one connection may not affect another connection in the same process.

**Practice.** Name the setting scope and explain where it is applied for each relevant connection.

**Example (illustrative).** A connection enables its documented foreign-key setting on open.

**Limits.** State whether each setting is connection-local or persistent; do not generalize foreign-key scope to every PRAGMA. Never disable enforcement on a production database for a demonstration. The example is illustrative, not an executed result.

**Result to check.** Open two independent disposable connections, explicitly set `PRAGMA foreign_keys=ON` outside a transaction on the first, and query the effective setting on both. Set the second explicitly as required and confirm invalid fixture inserts are rejected when enforcement is enabled.

**Evidence.** [SQLite PRAGMA foreign_keys](https://www.sqlite.org/pragma.html#pragma_foreign_keys) — Foreign-key enforcement belongs to the connection and changes cannot take effect inside an active transaction; applications should not rely on the compiled default. Live reference reviewed; target execution and README adoption remain unverified.
