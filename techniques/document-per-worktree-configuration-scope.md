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

**Problem.** A repository configures behavior differently in separate worktrees. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the configuration scope and distinguish shared settings from local worktree settings.

**Example (illustrative).** A worktree-specific checkout setting differs from the repository-wide default.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the effective configuration in both worktrees.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
