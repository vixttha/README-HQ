<!-- catalog
{
  "title": "Identify linked worktree location assumptions",
  "summary": "Document the actual Git-root discovery route instead of assuming a local .git directory is always a directory.",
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
  "use_when": "A script expects a conventional repository directory layout."
}
-->

# Identify linked worktree location assumptions

**Use when.** A script expects a conventional repository directory layout.

**Problem.** Assuming a linked worktree lives inside the primary checkout can break commands when it is located elsewhere.

**Practice.** Document the actual Git-root discovery route instead of assuming a local .git directory is always a directory.

**Example (illustrative).** A linked worktree uses a Git metadata reference file.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** From a subdirectory in a linked fixture, compare `git rev-parse --show-toplevel`, `git rev-parse --git-dir`, and `git rev-parse --git-common-dir`. Use Git's resolved paths rather than constructing `.git` paths manually.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Details. A linked checkout has a Git pointer file and private administrative path. Mechanism inspected; README adoption and target execution remain unverified.
