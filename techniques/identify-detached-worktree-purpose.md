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

**Problem.** A worktree is used for inspection rather than ongoing development. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe detached commit inspection separately from worktree creation on a development branch.

**Example (illustrative).** A read-only historical review uses an exact detached revision.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the checked-out revision and branch state.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
