<!-- catalog
{
  "title": "Document test fixture dependency graph",
  "summary": "Link the real dependency order and explain what readers must prepare outside the fixture system.",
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
  "use_when": "Several fixtures depend on other setup components."
}
-->

# Document test fixture dependency graph

**Use when.** Several fixtures depend on other setup components.

**Problem.** A fixture may depend on other setup steps that are not obvious from the test body, making isolated reproduction fail.

**Practice.** Link the real dependency order and explain what readers must prepare outside the fixture system.

**Example (illustrative).** A database fixture depends on a temporary data directory fixture.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect the actual fixture dependencies and setup sequence.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
