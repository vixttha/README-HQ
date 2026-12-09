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

**Problem.** A fixture setup fails before the test body runs. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe how the failure is reported and distinguish it from a tested assertion failure.

**Example (illustrative).** A temporary service cannot start, so the dependent test never reaches its assertions.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the setup error and confirm the test body's execution status.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
