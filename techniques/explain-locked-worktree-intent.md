<!-- catalog
{
  "title": "Explain locked worktree intent",
  "summary": "Describe a documented lock reason and distinguish temporarily inaccessible state from abandoned work.",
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
  "use_when": "A linked working directory may be temporarily unavailable."
}
-->

# Explain locked worktree intent

**Use when.** A linked working directory may be temporarily unavailable.

**Problem.** An intentionally locked worktree can be mistaken for abandoned metadata and removed by maintenance.

**Practice.** Describe a documented lock reason and distinguish temporarily inaccessible state from abandoned work.

**Example (illustrative).** A worktree on removable storage is retained with a stated reason.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Read `git worktree list --porcelain` for the lock and reason, and use `git worktree prune --dry-run --verbose` only for nonmutating inspection. Do not unlock or remove an unavailable worktree without authorization.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Lock; list. A lock protects worktree administration against automatic pruning and can include a reason. Mechanism inspected; README adoption and target execution remain unverified.
