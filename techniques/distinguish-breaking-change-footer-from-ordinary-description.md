<!-- catalog
{
  "title": "Distinguish breaking change footer from ordinary description",
  "summary": "Show accepted breaking-change markers and migration detail.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "conventional-commits",
    "research-expansion",
    "expansion-v0110",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Structured commit parsing recognizes breaking markers."
}
-->

# Distinguish breaking change footer from ordinary description

**Use when.** Structured commit parsing recognizes breaking markers.

**Problem.** A natural-language warning is missed by automation.

**Practice.** Show accepted breaking-change markers and migration detail.

**Example (illustrative).** A commit records a breaking footer and replacement command.

**Limits.** Inspect the repository's configured parser, squash policy and release automation. A structured message does not prove semantic correctness or automatically trigger publication. The example is illustrative, not an executed result.

**Result to check.** Parse the example using project tooling.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Specification clauses 11–13](https://www.conventionalcommits.org/en/v1.0.0/). Breaking changes can use the designated footer or exclamation marker; migration details still depend on the project. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
