<!-- catalog
{
  "title": "Document cache capacity refusal behavior",
  "summary": "State the configured policy and the supported response to capacity errors.",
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
  "use_when": "A service can reject new writes rather than evict keys."
}
-->

# Document cache capacity refusal behavior

**Use when.** A service can reject new writes rather than evict keys.

**Problem.** Operators misread a memory-limit write error as a connectivity failure.

**Practice.** State the configured policy and the supported response to capacity errors.

**Example (illustrative).** An isolated no-eviction fixture rejects a new write at its controlled limit.

**Limits.** Use an isolated Redis instance with the documented memory policy. Expiration and eviction differ, and cache behavior is not a durable-storage guarantee; avoid stressing production capacity. The example is illustrative, not an executed result.

**Result to check.** Observe the documented failure without affecting live data.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/reference/eviction/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
