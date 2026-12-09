<!-- catalog
{
  "title": "Document per-worktree configuration scope",
  "summary": "Name the configuration scope and distinguish shared settings from local worktree settings.",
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
  "use_when": "A repository configures behavior differently in separate worktrees."
}
-->

# Document per-worktree configuration scope

**Use when.** A repository configures behavior differently in separate worktrees.

**Problem.** Changing repository-wide configuration when only one worktree needs an override can unexpectedly affect other checkouts.

**Practice.** Name the configuration scope and distinguish shared settings from local worktree settings.

**Example (illustrative).** A worktree-specific checkout setting differs from the repository-wide default.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** In a disposable repository with the extension already enabled, compare `git config --show-origin --show-scope --get example.setting` in two worktrees after a harmless scoped override. Confirm only the intended worktree sees the override; document older-client restrictions before proposing extension adoption.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Configuration file. Configuration is normally shared; enabling the worktree configuration extension permits scoped overrides and introduces older-client compatibility concerns. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
