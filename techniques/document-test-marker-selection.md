<!-- catalog
{
  "title": "Document test marker selection",
  "summary": "Name the actual marker expression used for a focused run and which categories remain outside it.",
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
  "use_when": "A suite groups tests by task or cost."
}
-->

# Document test marker selection

**Use when.** A suite groups tests by task or cost.

**Problem.** A suite groups tests by task or cost. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual marker expression used for a focused run and which categories remain outside it.

**Example (illustrative).** A fast run selects unit tests while integration tests require another invocation.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the selected test list for the documented expression.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
