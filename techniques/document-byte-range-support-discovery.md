<!-- catalog
{
  "title": "Document byte range support discovery",
  "summary": "Show how the service advertises range support and give a small bounded request.",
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
  "use_when": "A download service may support partial retrieval."
}
-->

# Document byte range support discovery

**Use when.** A download service may support partial retrieval.

**Problem.** Clients assume all servers can resume or seek through a file.

**Practice.** Show how the service advertises range support and give a small bounded request.

**Example (illustrative).** A test download asks for bytes 0 through 15.

**Limits.** Use a controlled resource with known content and validators. Range support is optional; a successful partial response must be checked for actual returned range and resource version. The example is illustrative, not an executed result.

**Result to check.** Inspect response status and the returned byte count.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
