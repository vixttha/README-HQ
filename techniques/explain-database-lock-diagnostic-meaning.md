<!-- catalog
{
  "title": "Explain database lock diagnostic meaning",
  "summary": "Distinguish the actual contention diagnostic from corruption or authentication failure.",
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
  "use_when": "A database operation encounters a lock or busy condition."
}
-->

# Explain database lock diagnostic meaning

**Use when.** A database operation encounters a lock or busy condition.

**Problem.** A busy or locked error may indicate a different contention condition than a corrupted database.

**Practice.** Distinguish the actual contention diagnostic from corruption or authentication failure.

**Example (illustrative).** A second disposable writer receives the documented busy outcome.

**Limits.** Do not infer corruption from lock contention. Do not delete database sidecars or repeatedly retry without a bound; use error-specific recovery. The example is illustrative, not an executed result.

**Result to check.** Create two connections to a disposable database, use a bounded busy timeout and hold an authorized write transaction in the first. Attempt a competing write in the second and record the driver's numeric or symbolic error. Release the first transaction and verify the documented retry or rollback path.

**Evidence.** [SQLite primary and extended result codes](https://sqlite.org/rescode.html) — BUSY commonly involves competing connections; LOCKED describes same-connection or shared-cache conflicts. Corruption has a different result code. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [SQLITE_BUSY and SQLITE_LOCKED](https://www.sqlite.org/rescode.html). The codes distinguish conflicts across connections from certain same-connection/shared-cache conflicts; neither automatically means corruption. Live reference. This establishes source context only; the target check has not been executed.
