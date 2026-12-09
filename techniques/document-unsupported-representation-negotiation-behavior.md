<!-- catalog
{
  "title": "Document unsupported representation negotiation behavior",
  "summary": "Give an unsupported preference example and document the actual fallback or error behavior.",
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
  "use_when": "A service supports a finite set of formats."
}
-->

# Document unsupported representation negotiation behavior

**Use when.** A service supports a finite set of formats.

**Problem.** Readers cannot predict what happens if a requested format is unavailable.

**Practice.** Give an unsupported preference example and document the actual fallback or error behavior.

**Example (illustrative).** A client requests an unavailable image format and receives the documented result.

**Limits.** Check actual response media type and variation headers rather than assuming the requested format was selected. Test unsupported preferences and cache variants with synthetic content. The example is illustrative, not an executed result.

**Result to check.** Send the unsupported request against a test instance.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
