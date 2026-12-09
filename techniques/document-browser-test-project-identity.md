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

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect the actual project configuration and recorded job result.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
