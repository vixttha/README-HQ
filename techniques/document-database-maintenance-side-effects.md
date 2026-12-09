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

**Problem.** A maintenance command changes physical storage or statistics. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State what it modifies, expected access requirements and when it is appropriate.

**Example (illustrative).** A compaction operation changes the database's physical representation without a promised logical change.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Use a disposable copy and compare relevant logical data before and after.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
