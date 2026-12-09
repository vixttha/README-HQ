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

**Problem.** A linked working directory may be temporarily unavailable. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe a documented lock reason and distinguish temporarily inaccessible state from abandoned work.

**Example (illustrative).** A worktree on removable storage is retained with a stated reason.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect its worktree status and avoid treating absence as deletion authority.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
