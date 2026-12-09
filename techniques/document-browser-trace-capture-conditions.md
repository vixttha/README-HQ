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

**Problem.** A test retains traces only under selected conditions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State when a trace is recorded and where authorized readers can inspect it, rather than promising a trace for every run.

**Example (illustrative).** A failed fixture is retried with tracing enabled.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the configured trace mode and retained fixture artifact.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
