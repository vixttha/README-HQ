<!-- catalog
{
  "title": "Distinguish response storage prohibition from mandatory revalidation",
  "summary": "Explain whether the documented response may be stored and when it must be validated.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A web service assigns cache directives to responses."
}
-->

# Distinguish response storage prohibition from mandatory revalidation

**Use when.** A web service assigns cache directives to responses.

**Problem.** Readers interpret no-cache and no-store as identical promises.

**Practice.** Explain whether the documented response may be stored and when it must be validated.

**Example (illustrative).** A public dynamic catalog can be stored but checked before reuse; a sensitive response is not stored.

**Limits.** Match the response directives, cache type and variation rules. Freshness is not proof of a recent origin update; do not use live personalized responses as cache-sharing fixtures. The example is illustrative, not an executed result.

**Result to check.** Inspect directives for the two test responses.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
