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

**Problem.** A selected marker can exclude required tests while the remaining run still reports success.

**Practice.** Name the actual marker expression used for a focused run and which categories remain outside it.

**Example (illustrative).** A fast run selects unit tests while integration tests require another invocation.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect the selected test list for the documented expression.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
