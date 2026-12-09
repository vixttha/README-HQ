<!-- catalog
{
  "title": "Explain optional commit scope semantics",
  "summary": "Describe project-specific scope vocabulary and its purpose.",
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
  "use_when": "Commit messages include component scopes."
}
-->

# Explain optional commit scope semantics

**Use when.** Commit messages include component scopes.

**Problem.** Readers invent unrelated scope names.

**Practice.** Describe project-specific scope vocabulary and its purpose.

**Example (illustrative).** A parser scope identifies that subsystem.

**Limits.** Inspect the repository's configured parser, squash policy and release automation. A structured message does not prove semantic correctness or automatically trigger publication. The example is illustrative, not an executed result.

**Result to check.** Check sample messages against repository conventions.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Specification clause 4](https://www.conventionalcommits.org/en/v1.0.0/). Scope is optional and describes a codebase section; allowed local vocabulary is project-specific. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
