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

**Result to check.** Inspect `git -C path/to/worktree status --short --untracked-files=all` and separately account for ignored files and submodules. After authorized preservation or cleanup, remove only the designated clean linked worktree without force; compare `git worktree list` and the branch commit before and after.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-worktree/2.48.0) — Commands: remove; options: force. The removal command normally rejects dirty linked worktrees and cannot remove the main worktree. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
