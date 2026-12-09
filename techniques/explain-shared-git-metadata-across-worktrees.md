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

**Result to check.** Inspect the worktree inventory and corresponding working paths.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
