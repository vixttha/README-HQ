<!-- catalog
{
  "title": "Document readable cross-origin response headers",
  "summary": "Identify which additional response headers the API exposes to the browser.",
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
  "use_when": "Browser code needs a non-default response header."
}
-->

# Document readable cross-origin response headers

**Use when.** Browser code needs a non-default response header.

**Problem.** A header visible in the network inspector is unavailable to application code.

**Practice.** Identify which additional response headers the API exposes to the browser.

**Example (illustrative).** The client can read a documented custom result identifier when it is exposed.

**Limits.** Use a real browser at the documented origin with a harmless test endpoint. A successful terminal request does not establish browser access, and CORS is not a substitute for server authorization. The example is illustrative, not an executed result.

**Result to check.** Read the header through the supported browser client.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
