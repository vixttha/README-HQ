<!-- catalog
{
  "title": "Separate structured commit convention from semantic correctness",
  "summary": "Require the actual change to justify the declared type.",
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
  "use_when": "A commit message passes format checks."
}
-->

# Separate structured commit convention from semantic correctness

**Use when.** A commit message passes format checks.

**Problem.** Readers treat syntactic compliance as evidence of correct compatibility classification.

**Practice.** Require the actual change to justify the declared type.

**Example (illustrative).** A fix label is reviewed against behavior rather than syntax alone.

**Limits.** Inspect the repository's configured parser, squash policy and release automation. A structured message does not prove semantic correctness or automatically trigger publication. The example is illustrative, not an executed result.

**Result to check.** Compare the stated type with the actual diff.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Specification clauses 2–3](https://www.conventionalcommits.org/en/v1.0.0/). The specification ties types to the actual nature of changes; a parser cannot establish correctness. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
