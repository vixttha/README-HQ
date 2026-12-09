<!-- catalog
{
  "title": "Document test setup failure scope",
  "summary": "Describe how the failure is reported and distinguish it from a tested assertion failure.",
  "tasks": [
    "verification",
    "quickstart"
  ],
  "tags": [
    "test-design",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A fixture setup fails before the test body runs."
}
-->

# Document test setup failure scope

**Use when.** A fixture setup fails before the test body runs.

**Problem.** A failure before a test body executes may be mistaken for an assertion failure in the product behavior.

**Practice.** Describe how the failure is reported and distinguish it from a tested assertion failure.

**Example (illustrative).** A temporary service cannot start, so the dependent test never reaches its assertions.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect the setup error and confirm the test body's execution status.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
