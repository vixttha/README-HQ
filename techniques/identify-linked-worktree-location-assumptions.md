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

**Problem.** A script expects a conventional repository directory layout. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Document the actual Git-root discovery route instead of assuming a local .git directory is always a directory.

**Example (illustrative).** A linked worktree uses a Git metadata reference file.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Run a harmless repository-root discovery command from the linked fixture.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
