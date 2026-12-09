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

**Problem.** An agent can report a clean repository from one worktree while another contains uncommitted changes.

**Practice.** Report local status for the intended worktree instead of inferring cleanliness from another.

**Example (illustrative).** A clean main worktree coexists with edits in a development worktree.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Inspect both working directory statuses independently.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
