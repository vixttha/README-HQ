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

**Problem.** A database operation encounters a lock or busy condition. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Distinguish the actual contention diagnostic from corruption or authentication failure.

**Example (illustrative).** A second disposable writer receives the documented busy outcome.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Reproduce contention with controlled connections and inspect the result.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
