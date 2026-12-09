<!-- catalog
{
  "title": "Document reflog time selector interpretation",
  "summary": "Resolve the chosen entry to an exact commit before citing it.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-reflog",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Recovery examples reference previous ref positions."
}
-->

# Document reflog time selector interpretation

**Use when.** Recovery examples reference previous ref positions.

**Problem.** Readers treat relative positions as immutable IDs.

**Practice.** Resolve the chosen entry to an exact commit before citing it.

**Example (illustrative).** A prior HEAD entry resolves to a recorded SHA.

**Limits.** Reflogs are repository-local and subject to expiration. Inspect objects without changing references first, and use an isolated recovery branch when needed; do not promise remote recovery of a missing local reflog. The example is illustrative, not an executed result.

**Result to check.** Verify the resolved commit before any recovery.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-reflog). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
