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

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect the configured trace mode and retained fixture artifact.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
