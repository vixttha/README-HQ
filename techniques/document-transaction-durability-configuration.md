<!-- catalog
{
  "title": "Document transaction durability configuration",
  "summary": "Describe the actual configured mode and its documented tradeoffs without promising protection from every failure.",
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
  "use_when": "Database durability depends on effective synchronization settings."
}
-->

# Document transaction durability configuration

**Use when.** Database durability depends on effective synchronization settings.

**Problem.** A successful transaction does not imply identical crash durability under all synchronization configurations.

**Practice.** Describe the actual configured mode and its documented tradeoffs without promising protection from every failure.

**Example (illustrative).** A durability-sensitive fixture records its synchronization mode alongside journal mode.

**Limits.** Do not infer power-loss durability from an ordinary successful commit. Filesystem and VFS behavior also matter; avoid destructive crash simulations on real data. The example is illustrative, not an executed result.

**Result to check.** On every relevant disposable connection, query `PRAGMA main.journal_mode` and `PRAGMA main.synchronous` and map the returned integer to the documented setting. Compare the pair against the project's stated crash model; report configuration inspection separately from actual crash testing.

**Evidence.** [SQLite synchronous modes](https://www.sqlite.org/pragma.html#pragma_synchronous) — The setting interacts with journal mode and failure type; FULL in WAL and FULL in rollback-journal mode do not necessarily offer identical power-loss durability. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PRAGMA synchronous](https://www.sqlite.org/pragma.html#pragma_synchronous). Durability depends on synchronous and journal settings plus failure conditions. A successful commit is not universal power-loss protection. Live reference. This establishes source context only; the target check has not been executed.
