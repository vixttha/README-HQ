<!-- catalog
{
  "title": "Document browser trace capture conditions",
  "summary": "State when a trace is recorded and where authorized readers can inspect it, rather than promising a trace for every run.",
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
  "use_when": "A test retains traces only under selected conditions."
}
-->

# Document browser trace capture conditions

**Use when.** A test retains traces only under selected conditions.

**Problem.** A missing trace may reflect capture settings rather than the absence of a failure.

**Practice.** State when a trace is recorded and where authorized readers can inspect it, rather than promising a trace for every run.

**Example (illustrative).** A failed fixture is retried with tracing enabled.

**Limits.** Do not promise trace availability for every run. Access, capture mode, retention and retry policy affect the available evidence. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective trace option and use a disposable test with a known failure and retry behavior. Verify whether the expected trace is retained for each relevant attempt, and report absent artifacts explicitly.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/trace-viewer#tracing-on-ci). Trace capture can be limited to particular retry or failure conditions. Live reference; target execution and README adoption remain unverified.
