<!-- catalog
{
  "title": "Distinguish persistent key from absent key in lifetime results",
  "summary": "Document the distinct results and their recovery meaning.",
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
  "use_when": "A lifetime query returns special values for different key states."
}
-->

# Distinguish persistent key from absent key in lifetime results

**Use when.** A lifetime query returns special values for different key states.

**Problem.** Automation treats a missing key as a permanent key.

**Practice.** Document the distinct results and their recovery meaning.

**Example (illustrative).** The fixture covers one absent and one non-expiring key.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Query both fixture keys and compare their reported states.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/commands/expire/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
