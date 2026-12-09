<!-- catalog
{
  "title": "Distinguish requested and returned byte ranges",
  "summary": "Show how to interpret returned interval and total length before assembling data.",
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
  "use_when": "A server can return a partial response."
}
-->

# Distinguish requested and returned byte ranges

**Use when.** A server can return a partial response.

**Problem.** Readers concatenate data without checking its actual range.

**Practice.** Show how to interpret returned interval and total length before assembling data.

**Example (illustrative).** The first 16 bytes are labeled with their start, end and total size.

**Limits.** Use a controlled resource with known content and validators. Range support is optional; a successful partial response must be checked for actual returned range and resource version. The example is illustrative, not an executed result.

**Result to check.** Compare returned range metadata with the downloaded fixture bytes.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
