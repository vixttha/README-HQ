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

**Problem.** Users can edit an inactive configuration file or override the wrong setting and obtain a misleading test result.

**Practice.** Name the effective configuration source and how the documented invocation selects a different one.

**Example (illustrative).** A dedicated integration configuration changes the test environment without altering the default file.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect the effective test configuration for both invocations.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
