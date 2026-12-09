<!-- catalog
{
  "title": "Document database maintenance side effects",
  "summary": "State what it modifies, expected access requirements and when it is appropriate.",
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
  "use_when": "A maintenance command changes physical storage or statistics."
}
-->

# Document database maintenance side effects

**Use when.** A maintenance command changes physical storage or statistics.

**Problem.** A maintenance operation can rewrite files, change disk usage or require exclusive access, surprising an active application.

**Practice.** State what it modifies, expected access requirements and when it is appropriate.

**Example (illustrative).** A compaction operation changes the database's physical representation without a promised logical change.

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Use a disposable copy and compare relevant logical data before and after.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
