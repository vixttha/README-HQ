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

**Problem.** A branch may already be checked out in another worktree. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the supported branch selection or reuse route without instructing readers to force checkout.

**Example (illustrative).** A development branch is used in one existing worktree.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the worktree list before choosing a new checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
