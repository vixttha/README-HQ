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

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Read back journal and synchronous settings on a disposable database; compare with the stated durability guarantee without deliberately disrupting live equipment.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PRAGMA synchronous](https://www.sqlite.org/pragma.html#pragma_synchronous). Durability depends on synchronous and journal settings plus failure conditions. A successful commit is not universal power-loss protection. Live reference. This establishes source context only; the target check has not been executed.
