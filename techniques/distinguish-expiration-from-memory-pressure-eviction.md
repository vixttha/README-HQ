<!-- catalog
{
  "title": "Distinguish expiration from memory-pressure eviction",
  "summary": "Describe expiration and memory-pressure removal as separate mechanisms.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "redis-eviction",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A cache removes keys for more than one reason."
}
-->

# Distinguish expiration from memory-pressure eviction

**Use when.** A cache removes keys for more than one reason.

**Problem.** Readers assume all missing values reached their configured time limit.

**Practice.** Describe expiration and memory-pressure removal as separate mechanisms.

**Example (illustrative).** A disposable key may disappear early when the configured cache exceeds its memory budget.

**Limits.** Use an isolated Redis instance with the documented memory policy. Expiration and eviction differ, and cache behavior is not a durable-storage guarantee; avoid stressing production capacity. The example is illustrative, not an executed result.

**Result to check.** Inspect the configured policy and controlled test metrics.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/reference/eviction/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
