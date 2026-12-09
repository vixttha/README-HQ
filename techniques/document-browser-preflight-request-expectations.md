<!-- catalog
{
  "title": "Document browser preflight request expectations",
  "summary": "Name the expected preflight and its relationship to the following request.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "browser-cross-origin",
    "research-expansion",
    "expansion-v015",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An API accepts cross-origin requests with custom headers or methods."
}
-->

# Document browser preflight request expectations

**Use when.** An API accepts cross-origin requests with custom headers or methods.

**Problem.** Readers mistake an OPTIONS request for the intended application operation.

**Practice.** Name the expected preflight and its relationship to the following request.

**Example (illustrative).** The browser asks whether a custom header is permitted before issuing the test request.

**Limits.** Use a real browser at the documented origin with a harmless test endpoint. A successful terminal request does not establish browser access, and CORS is not a substitute for server authorization. The example is illustrative, not an executed result.

**Result to check.** Inspect the preflight and actual request in browser developer tools.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
