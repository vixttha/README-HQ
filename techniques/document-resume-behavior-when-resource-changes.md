<!-- catalog
{
  "title": "Document resume behavior when resource changes",
  "summary": "Describe the validator-aware resume condition and full-download fallback.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "http-ranges",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A client resumes an interrupted transfer."
}
-->

# Document resume behavior when resource changes

**Use when.** A client resumes an interrupted transfer.

**Problem.** Partial bytes from different versions may be combined incorrectly.

**Practice.** Describe the validator-aware resume condition and full-download fallback.

**Example (illustrative).** If the resource changed, discard the old fragment and retrieve the full new file.

**Limits.** Use a controlled resource with known content and validators. Range support is optional; a successful partial response must be checked for actual returned range and resource version. The example is illustrative, not an executed result.

**Result to check.** Modify a disposable resource between partial reads and check the fallback.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
