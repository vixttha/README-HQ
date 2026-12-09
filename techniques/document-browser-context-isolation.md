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

**Limits.** Browser context isolation does not isolate a shared backend, database or external account. Persistent context behavior requires its own check. The example is illustrative, not an executed result.

**Result to check.** Create two fixture contexts; write a synthetic cookie or local-storage key in one and verify it is absent in the other. Close and recreate the first context and inspect the declared lifetime of its state.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/browser-contexts). Browser contexts provide separate browser-side storage for test isolation. Live reference; target execution and README adoption remain unverified.
