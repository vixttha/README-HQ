<!-- catalog
{
  "title": "Show nonmutating inspection before ref recovery",
  "summary": "Show inspection of the recovered commit and creation of a separate recovery branch if needed.",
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
  "use_when": "A maintainer discovers a previous branch tip."
}
-->

# Show nonmutating inspection before ref recovery

**Use when.** A maintainer discovers a previous branch tip.

**Problem.** Users move their current branch before checking the recovered content.

**Practice.** Show inspection of the recovered commit and creation of a separate recovery branch if needed.

**Example (illustrative).** Inspect the old tree in a disposable clone.

**Limits.** Reflogs are repository-local and subject to expiration. Inspect objects without changing references first, and use an isolated recovery branch when needed; do not promise remote recovery of a missing local reflog. The example is illustrative, not an executed result.

**Result to check.** Confirm content without rewriting an existing branch.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-reflog). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
