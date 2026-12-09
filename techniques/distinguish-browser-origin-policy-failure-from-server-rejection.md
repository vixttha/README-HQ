<!-- catalog
{
  "title": "Distinguish browser origin policy failure from server rejection",
  "summary": "Show the browser diagnostic route and explain why a server-only test is insufficient.",
  "tasks": [
    "first-result",
    "verification"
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
  "use_when": "A browser calls an API on a different origin."
}
-->

# Distinguish browser origin policy failure from server rejection

**Use when.** A browser calls an API on a different origin.

**Problem.** A command-line request succeeds while the browser cannot read the response.

**Practice.** Show the browser diagnostic route and explain why a server-only test is insufficient.

**Example (illustrative).** The same fixture works in a terminal but is blocked in a browser from an unapproved origin.

**Limits.** Use a real browser at the documented origin with a harmless test endpoint. A successful terminal request does not establish browser access, and CORS is not a substitute for server authorization. The example is illustrative, not an executed result.

**Result to check.** Compare the browser network report with the server response.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
