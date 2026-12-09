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

**Problem.** A test configuration runs setup dependencies before target tests. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify setup-only outcomes and the actual end-user task tested afterward.

**Example (illustrative).** A login setup project completes before a separate export journey.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect both results instead of counting setup as the user journey.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
