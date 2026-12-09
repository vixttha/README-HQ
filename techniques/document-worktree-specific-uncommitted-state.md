<!-- catalog
{
  "title": "Document worktree-specific uncommitted state",
  "summary": "Report local status for the intended worktree instead of inferring cleanliness from another.",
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
  "use_when": "Several working directories may each contain pending edits."
}
-->

# Document worktree-specific uncommitted state

**Use when.** Several working directories may each contain pending edits.

**Problem.** Several working directories may each contain pending edits. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Report local status for the intended worktree instead of inferring cleanliness from another.

**Example (illustrative).** A clean main worktree coexists with edits in a development worktree.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect both working directory statuses independently.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
