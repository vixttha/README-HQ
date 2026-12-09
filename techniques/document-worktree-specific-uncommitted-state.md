<!-- catalog
{
  "title": "Document worktree-specific uncommitted state",
  "summary": "Report local status for the intended worktree instead of inferring cleanliness from another.",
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
  "use_when": "Several working directories may each contain pending edits."
}
-->

# Document worktree-specific uncommitted state

**Use when.** Several working directories may each contain pending edits.

**Problem.** An agent can report a clean repository from one worktree while another contains uncommitted changes.

**Practice.** Report local status for the intended worktree instead of inferring cleanliness from another.

**Example (illustrative).** A clean main worktree coexists with edits in a development worktree.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Use `git worktree list --porcelain` to identify paths; run `git -C path/to/worktree status --porcelain` for each relevant path. Report inaccessible paths as unknown rather than clean.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Add; refs. Linked worktrees have separate index and HEAD state. Mechanism inspected; README adoption and target execution remain unverified.
