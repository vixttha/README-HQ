<!-- catalog
{
  "title": "Explain browser test base URL selection",
  "summary": "Name the effective base URL and ensure a local test cannot silently become a production operation.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "browser-testing",
    "research-expansion",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser test uses relative navigation paths."
}
-->

# Explain browser test base URL selection

**Use when.** A browser test uses relative navigation paths.

**Problem.** A relative test URL can reach a wrong host if the configured base URL differs from the documented target.

**Practice.** Name the effective base URL and ensure a local test cannot silently become a production operation.

**Example (illustrative).** A fixture navigates relative to its dedicated local test server.

**Limits.** A relative route does not guarantee a safe destination. Validate the actual origin and avoid production accounts and destructive operations. The example is illustrative, not an executed result.

**Result to check.** Record the effective fixture baseURL, resolve the expected relative route, and verify the origin before navigation or mutation. Use a local or explicitly authorized synthetic test service and assert the resulting URL.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/api/class-testoptions#test-options-base-url). Relative navigation uses the configured baseURL when applicable. Live reference; target execution and README adoption remain unverified.
