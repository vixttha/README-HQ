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

**Problem.** Several fixtures depend on other setup components. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Link the real dependency order and explain what readers must prepare outside the fixture system.

**Example (illustrative).** A database fixture depends on a temporary data directory fixture.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the actual fixture dependencies and setup sequence.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
