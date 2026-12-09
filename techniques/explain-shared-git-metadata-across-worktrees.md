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

**Problem.** A repository uses several linked worktrees. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State which repository objects and references are shared and which working directories are separate.

**Example (illustrative).** Two worktrees share repository history but have different checked-out files.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the worktree inventory and corresponding working paths.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
