<!-- catalog
{
  "title": "Identify detached worktree purpose",
  "summary": "Describe detached commit inspection separately from worktree creation on a development branch.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "git-workspaces",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A worktree is used for inspection rather than ongoing development."
}
-->

# Identify detached worktree purpose

**Use when.** A worktree is used for inspection rather than ongoing development.

**Problem.** A detached worktree can accumulate commits without an ordinary branch name retaining them.

**Practice.** Describe detached commit inspection separately from worktree creation on a development branch.

**Example (illustrative).** A read-only historical review uses an exact detached revision.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** In a disposable repository, create an inspection worktree with `git worktree add --detach path/to/review COMMIT`, confirm its HEAD equals the requested commit and `git symbolic-ref -q HEAD` reports no branch. Preserve any intentional edits before cleanup.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Options: --detach. A worktree can be created with detached HEAD for a chosen revision. Mechanism inspected; README adoption and target execution remain unverified.
