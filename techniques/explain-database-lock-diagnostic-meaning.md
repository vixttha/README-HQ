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

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Create controlled contention using disposable connections; record the actual error code and the documented recovery route.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [SQLITE_BUSY and SQLITE_LOCKED](https://www.sqlite.org/rescode.html). The codes distinguish conflicts across connections from certain same-connection/shared-cache conflicts; neither automatically means corruption. Live reference. This establishes source context only; the target check has not been executed.
