<!-- catalog
{
  "title": "Distinguish generated case cache from durable regression fixture",
  "summary": "Document cache reuse and a committed explicit reproduction separately.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "hypothesis-replay",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A property framework saves failures locally."
}
-->

# Distinguish generated case cache from durable regression fixture

**Use when.** A property framework saves failures locally.

**Problem.** Fresh clones lack the previous failure database.

**Practice.** Document cache reuse and a committed explicit reproduction separately.

**Example (illustrative).** CI restores a cache while a unit test preserves the known input.

**Limits.** Keep a minimized readable failing input whenever possible. Replay blobs and the example database depend on framework and test settings; cache presence is not durable regression coverage. The example is illustrative, not an executed result.

**Result to check.** Run from a fresh checkout without the cache.

**Evidence.** [Primary research lead](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
