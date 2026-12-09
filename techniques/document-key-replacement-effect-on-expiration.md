<!-- catalog
{
  "title": "Document key replacement effect on expiration",
  "summary": "Name the write form used and whether expiration is preserved or reset.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "redis-expiration",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A service rewrites keys that may have a time limit."
}
-->

# Document key replacement effect on expiration

**Use when.** A service rewrites keys that may have a time limit.

**Problem.** Readers assume replacing a value always retains its previous expiry.

**Practice.** Name the write form used and whether expiration is preserved or reset.

**Example (illustrative).** An update that preserves the timeout uses the documented option.

**Limits.** Use disposable keys and the actual server release. TTL sentinel results and replacement behavior depend on the operation; expiration cannot be used as a substitute for durable retention. The example is illustrative, not an executed result.

**Result to check.** Write and update a fixture key, then inspect its remaining lifetime.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/commands/expire/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
