<!-- catalog
{
  "title": "Distinguish browser setup project and reader journey",
  "summary": "Identify setup-only outcomes and the actual end-user task tested afterward.",
  "tasks": [
    "verification",
    "quickstart"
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
  "use_when": "A test configuration runs setup dependencies before target tests."
}
-->

# Distinguish browser setup project and reader journey

**Use when.** A test configuration runs setup dependencies before target tests.

**Problem.** A setup project may create authentication state without ever exercising the user journey being claimed as tested.

**Practice.** Identify setup-only outcomes and the actual end-user task tested afterward.

**Example (illustrative).** A login setup project completes before a separate export journey.

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect both results instead of counting setup as the user journey.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
