<!-- catalog
{
  "title": "Document test configuration override location",
  "summary": "Name the effective configuration source and how the documented invocation selects a different one.",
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
  "use_when": "A test suite can use command-line and stored configuration."
}
-->

# Document test configuration override location

**Use when.** A test suite can use command-line and stored configuration.

**Problem.** A test suite can use command-line and stored configuration. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the effective configuration source and how the documented invocation selects a different one.

**Example (illustrative).** A dedicated integration configuration changes the test environment without altering the default file.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the effective test configuration for both invocations.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
