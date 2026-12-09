<!-- catalog
{
  "title": "Document commit type to release automation mapping",
  "summary": "State actual configured type-to-release behavior.",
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
  "use_when": "A repository uses structured commits."
}
-->

# Document commit type to release automation mapping

**Use when.** A repository uses structured commits.

**Problem.** Contributors assume every type changes release numbering.

**Practice.** State actual configured type-to-release behavior.

**Example (illustrative).** A documentation-only type may not trigger publication.

**Limits.** Inspect the repository's configured parser, squash policy and release automation. A structured message does not prove semantic correctness or automatically trigger publication. The example is illustrative, not an executed result.

**Result to check.** Inspect the release automation configuration.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Specification and SemVer FAQ](https://www.conventionalcommits.org/en/v1.0.0/). feat/fix and breaking-change mappings are described by the convention; actual release automation must be inspected. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
