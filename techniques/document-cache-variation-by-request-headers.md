<!-- catalog
{
  "title": "Document cache variation by request headers",
  "summary": "Name the request headers that influence the response and how the service declares variation.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "http-negotiation",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The same URL produces several negotiated representations."
}
-->

# Document cache variation by request headers

**Use when.** The same URL produces several negotiated representations.

**Problem.** Caches may be mistaken for serving one universal response.

**Practice.** Name the request headers that influence the response and how the service declares variation.

**Example (illustrative).** The catalog varies by language when language negotiation is enabled.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare response variants and the cache variation declaration.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
