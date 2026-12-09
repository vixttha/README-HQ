<!-- catalog
{
  "title": "Document browser test project identity",
  "summary": "State the actual named project, browser engine and relevant configuration rather than only saying browser tests passed.",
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
  "use_when": "A browser test suite defines multiple named configurations."
}
-->

# Document browser test project identity

**Use when.** A browser test suite defines multiple named configurations.

**Problem.** A test project name can conceal the browser, device or configuration that actually produced the result.

**Practice.** State the actual named project, browser engine and relevant configuration rather than only saying browser tests passed.

**Example (illustrative).** A named Firefox project tests the same fixture route as a Chromium project.

**Limits.** A project name is a label, not proof of its browser configuration. Keep the project configuration and actual result together. The example is illustrative, not an executed result.

**Result to check.** Record the selected project name, browser type, channel if configured, test runner version and actual report metadata. Run a harmless representative reader journey and associate its result with the exact project.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/test-projects). Named projects group test configurations and execution choices. Live reference; target execution and README adoption remain unverified.
