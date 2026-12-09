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

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect resolved navigation destinations and the configured server identity.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
