<!-- catalog
{
  "title": "Explain shared Git metadata across worktrees",
  "summary": "State which repository objects and references are shared and which working directories are separate.",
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
  "use_when": "A repository uses several linked worktrees."
}
-->

# Explain shared Git metadata across worktrees

**Use when.** A repository uses several linked worktrees.

**Problem.** Treating linked worktrees as independent repositories hides shared object storage and reference effects.

**Practice.** State which repository objects and references are shared and which working directories are separate.

**Example (illustrative).** Two worktrees share repository history but have different checked-out files.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Compare `git rev-parse --git-common-dir`, `git rev-parse --git-path HEAD` and a branch ref's resolved value in two linked worktrees. Document shared and separate state, including the bisect, rewritten and worktree ref exceptions.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Refs; details. Ordinary refs are generally shared; HEAD and several ref namespaces are worktree-specific. Mechanism inspected; README adoption and target execution remain unverified.
