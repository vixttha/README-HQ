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

**Problem.** A reader may initialize an external prerequisite too late or rely on incidental fixture order.

**Practice.** Link the real dependency order and explain what readers must prepare outside the fixture system.

**Example (illustrative).** A database fixture depends on a temporary data directory fixture.

**Limits.** The plan is not proof of successful setup. Equal-scope fixtures with ambiguous ordering need explicit dependencies rather than reliance on source position. The example is illustrative, not an executed result.

**Result to check.** Inspect fixture dependencies and run `pytest --setup-plan` in the trusted fixture. Compare the planned order with an actual `--setup-show` run using synthetic resources; identify externally provisioned dependencies.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/reference/fixtures.rst). Fixture instantiation depends on scope, dependency requests and autouse behavior rather than definition order alone. Source mechanism inspected; target execution and README adoption remain unverified.
