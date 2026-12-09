<!-- catalog
{
  "title": "Identify linked worktree location assumptions",
  "summary": "Document the actual Git-root discovery route instead of assuming a local .git directory is always a directory.",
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
  "use_when": "A script expects a conventional repository directory layout."
}
-->

# Identify linked worktree location assumptions

**Use when.** A script expects a conventional repository directory layout.

**Problem.** Assuming a linked worktree lives inside the primary checkout can break commands when it is located elsewhere.

**Practice.** Document the actual Git-root discovery route instead of assuming a local .git directory is always a directory.

**Example (illustrative).** A linked worktree uses a Git metadata reference file.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Run a harmless repository-root discovery command from the linked fixture.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
