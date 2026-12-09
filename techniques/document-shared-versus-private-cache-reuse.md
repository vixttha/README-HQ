<!-- catalog
{
  "title": "Document shared versus private cache reuse",
  "summary": "Identify which response classes are eligible for shared reuse and which are private.",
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
  "use_when": "A service returns both personalized and public representations."
}
-->

# Document shared versus private cache reuse

**Use when.** A service returns both personalized and public representations.

**Problem.** A shared intermediary may be treated as equivalent to a browser cache.

**Practice.** Identify which response classes are eligible for shared reuse and which are private.

**Example (illustrative).** An account-specific response is private while an anonymous catalog is public.

**Limits.** Match the response directives, cache type and variation rules. Freshness is not proof of a recent origin update; do not use live personalized responses as cache-sharing fixtures. The example is illustrative, not an executed result.

**Result to check.** Inspect headers and test with two separate synthetic sessions.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
