<!-- catalog
{
  "title": "Label cached data freshness",
  "summary": "Distinguish last successful observation from attempted refresh and show when cached data may be stale. Document whether offline mode serves a prior snapshot and how to refresh.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "offline"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A dashboard or query tool can return cached data without contacting its source."
}
-->

# Label cached data freshness

**Use when.** A dashboard or query tool can return cached data without contacting its source.

**Problem.** A dashboard or query tool can return cached data without contacting its source. Readers may otherwise misinterpret the actual state or scope.

**Practice.** Distinguish last successful observation from attempted refresh and show when cached data may be stale. Document whether offline mode serves a prior snapshot and how to refresh.

**Example.** Illustrative: a cached inventory shows its last successful synchronization time and an offline indicator.

**Limits.** Apply only if the target implements the described behavior. Keep private data and credentials out of public examples.

**Result to check.** With a disconnected source, verify the displayed snapshot time and refresh status; no live claim is made.

**Evidence.** [MDN HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) explains freshness and revalidation; the README adaptation is proposed. No verified reader outcome.
