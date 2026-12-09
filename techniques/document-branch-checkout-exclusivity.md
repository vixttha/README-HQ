<!-- catalog
{
  "title": "Document branch checkout exclusivity",
  "summary": "Explain the supported branch selection or reuse route without instructing readers to force checkout.",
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
  "use_when": "A branch may already be checked out in another worktree."
}
-->

# Document branch checkout exclusivity

**Use when.** A branch may already be checked out in another worktree.

**Problem.** Attempting to check out the same branch in another worktree can be rejected or violate assumptions about independent work.

**Practice.** Explain the supported branch selection or reuse route without instructing readers to force checkout.

**Example (illustrative).** A development branch is used in one existing worktree.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Inspect the worktree list before choosing a new checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
