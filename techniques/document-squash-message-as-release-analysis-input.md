<!-- catalog
{
  "title": "Document squash message as release analysis input",
  "summary": "Identify which resulting commit message the automation consumes.",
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
  "use_when": "A project squashes pull requests."
}
-->

# Document squash message as release analysis input

**Use when.** A project squashes pull requests.

**Problem.** Individual commits are not necessarily the final analyzed messages.

**Practice.** Identify which resulting commit message the automation consumes.

**Example (illustrative).** A pull request title becomes the squash subject.

**Limits.** Inspect the repository's configured parser, squash policy and release automation. A structured message does not prove semantic correctness or automatically trigger publication. The example is illustrative, not an executed result.

**Result to check.** Inspect the resulting test history and generated release decision.

**Evidence.** [Primary research lead](https://www.conventionalcommits.org/en/v1.0.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
