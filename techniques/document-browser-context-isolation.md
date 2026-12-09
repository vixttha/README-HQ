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

**Problem.** A browser test shares or isolates storage between cases. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State actual context lifetime and which data may persist across test actions.

**Example (illustrative).** A fresh context has no prior fixture cookie unless setup explicitly restores one.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect storage across two disposable contexts.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
