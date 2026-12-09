<!-- catalog
{
  "title": "Document eligibility boundary for memory eviction",
  "summary": "Name the eligible key class for the actual policy and separate it from persistent storage guarantees.",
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
  "use_when": "An eviction policy considers a subset of stored keys."
}
-->

# Document eligibility boundary for memory eviction

**Use when.** An eviction policy considers a subset of stored keys.

**Problem.** Readers assume every key has equal eligibility for removal.

**Practice.** Name the eligible key class for the actual policy and separate it from persistent storage guarantees.

**Example (illustrative).** A volatile-only policy considers keys with expiration rather than all stored keys.

**Limits.** Use an isolated Redis instance with the documented memory policy. Expiration and eviction differ, and cache behavior is not a durable-storage guarantee; avoid stressing production capacity. The example is illustrative, not an executed result.

**Result to check.** Inspect the policy and exercise an isolated fixture.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/reference/eviction/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
