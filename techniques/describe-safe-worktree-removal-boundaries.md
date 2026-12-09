<!-- catalog
{
  "title": "Describe safe worktree removal boundaries",
  "summary": "Explain the supported removal route and require readers to account for local modifications before removing it.",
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
  "use_when": "A linked working directory needs cleanup."
}
-->

# Describe safe worktree removal boundaries

**Use when.** A linked working directory needs cleanup.

**Problem.** A linked working directory needs cleanup. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the supported removal route and require readers to account for local modifications before removing it.

**Example (illustrative).** A disposable test worktree is removed while its branch history remains.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect status and worktree inventory before and after authorized cleanup.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
