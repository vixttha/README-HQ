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

**Result to check.** Inspect its worktree status and avoid treating absence as deletion authority.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
