<!-- catalog
{
  "title": "Document requested versus actual representation type",
  "summary": "Pair each supported request media preference with the actual response content type.",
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
  "use_when": "An endpoint can respond with more than one format."
}
-->

# Document requested versus actual representation type

**Use when.** An endpoint can respond with more than one format.

**Problem.** Consumers parse responses using an assumed format.

**Practice.** Pair each supported request media preference with the actual response content type.

**Example (illustrative).** A request asks for CSV and the response identifies CSV.

**Limits.** Check actual response media type and variation headers rather than assuming the requested format was selected. Test unsupported preferences and cache variants with synthetic content. The example is illustrative, not an executed result.

**Result to check.** Check the response header and decode each supported fixture.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
