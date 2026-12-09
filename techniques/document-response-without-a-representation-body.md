<!-- catalog
{
  "title": "Document response without a representation body",
  "summary": "Describe when clients retain previously stored data instead of decoding a new body.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "http-validation",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A conditional read may return a status without the requested payload."
}
-->

# Document response without a representation body

**Use when.** A conditional read may return a status without the requested payload.

**Problem.** A client tries to parse a nonexistent JSON body as a fresh response.

**Practice.** Describe when clients retain previously stored data instead of decoding a new body.

**Example (illustrative).** On an unchanged conditional read the client reuses its saved catalog.

**Limits.** Match representation identity and the supported HTTP precondition semantics. Weak validators do not establish byte equality; use disposable resources and avoid overwriting live concurrent changes. The example is illustrative, not an executed result.

**Result to check.** Execute the conditional read and confirm the client preserves its prior result.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
