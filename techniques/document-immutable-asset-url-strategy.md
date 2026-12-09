<!-- catalog
{
  "title": "Document immutable asset URL strategy",
  "summary": "Explain how a content change changes the asset reference and how HTML discovers it.",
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
  "use_when": "Static assets use content-derived filenames."
}
-->

# Document immutable asset URL strategy

**Use when.** Static assets use content-derived filenames.

**Problem.** Readers expect a changed asset at an unchanged URL with a long cache lifetime.

**Practice.** Explain how a content change changes the asset reference and how HTML discovers it.

**Example (illustrative).** A rebuilt stylesheet receives a new fingerprinted filename.

**Limits.** Match the response directives, cache type and variation rules. Freshness is not proof of a recent origin update; do not use live personalized responses as cache-sharing fixtures. The example is illustrative, not an executed result.

**Result to check.** Build two versions and confirm the entry document references the new asset.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
