<!-- catalog
{
  "title": "Document test fixture lifetime",
  "summary": "Explain the actual fixture scope and whether state is recreated per test or shared over a wider run.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "test-design",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A test suite reuses setup across tests."
}
-->

# Document test fixture lifetime

**Use when.** A test suite reuses setup across tests.

**Problem.** A test suite reuses setup across tests. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the actual fixture scope and whether state is recreated per test or shared over a wider run.

**Example (illustrative).** A temporary workspace is created for each case while a server fixture has wider scope.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect setup and teardown events for a controlled test pair.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
