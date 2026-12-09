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

**Limits.** Setup success is not user-journey success. Do not count setup tests as evidence of a reader task they did not execute. The example is illustrative, not an executed result.

**Result to check.** List the named setup and target projects; run the intended disposable target project and inspect the report for setup outcomes and the separate user-journey assertions. Record skipped dependent tests if setup fails.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/test-projects#dependencies). Project dependencies can run setup before the selected project tests. Live reference; target execution and README adoption remain unverified.
