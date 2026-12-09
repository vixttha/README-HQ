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

**Problem.** Removing a worktree without checking its uncommitted files can discard work that is not preserved in repository history.

**Practice.** Explain the supported removal route and require readers to account for local modifications before removing it.

**Example (illustrative).** A disposable test worktree is removed while its branch history remains.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Inspect status and worktree inventory before and after authorized cleanup.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
