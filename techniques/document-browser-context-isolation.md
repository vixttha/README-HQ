<!-- catalog
{
  "title": "Document browser context isolation",
  "summary": "State actual context lifetime and which data may persist across test actions.",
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
  "use_when": "A browser test shares or isolates storage between cases."
}
-->

# Document browser context isolation

**Use when.** A browser test shares or isolates storage between cases.

**Problem.** Sharing browser context can leak cookies, storage and permissions between otherwise independent tests.

**Practice.** State actual context lifetime and which data may persist across test actions.

**Example (illustrative).** A fresh context has no prior fixture cookie unless setup explicitly restores one.

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect storage across two disposable contexts.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
