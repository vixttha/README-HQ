<!-- catalog
{
  "title": "Document cache age versus representation freshness",
  "summary": "Explain the freshness lifetime and age information available from the actual caching layer.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "http-caching",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A response may come from an intermediary cache."
}
-->

# Document cache age versus representation freshness

**Use when.** A response may come from an intermediary cache.

**Problem.** Readers interpret a successful fetch as evidence the source was updated moments ago.

**Practice.** Explain the freshness lifetime and age information available from the actual caching layer.

**Example (illustrative).** A response has a 300-second lifetime and an age of 90 seconds.

**Limits.** Match the response directives, cache type and variation rules. Freshness is not proof of a recent origin update; do not use live personalized responses as cache-sharing fixtures. The example is illustrative, not an executed result.

**Result to check.** Inspect the age and directives on a controlled repeated request.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
