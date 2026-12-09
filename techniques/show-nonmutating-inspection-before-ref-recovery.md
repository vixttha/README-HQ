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

**Result to check.** Resolve the selected reflog entry to a full commit, inspect it with `git show --stat COMMIT`, and compare the current branch tip and status before and after. If restoration is authorized, preserve the object using a separate recovery branch rather than overwriting the existing ref.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-reflog/2.50.0) — Description. Prior reference values can identify objects without immediately changing a branch. Mechanism inspected; README adoption and target execution remain unverified.
