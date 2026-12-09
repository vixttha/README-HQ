<!-- catalog
{
  "title": "Document sparse checkout path coverage",
  "summary": "Identify the configured sparse selection and required paths for the documented task.",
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
  "use_when": "A partial working tree deliberately excludes tracked paths."
}
-->

# Document sparse checkout path coverage

**Use when.** A partial working tree deliberately excludes tracked paths.

**Problem.** A partial working tree deliberately excludes tracked paths. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the configured sparse selection and required paths for the documented task.

**Example (illustrative).** A documentation worktree includes guides but not runtime source directories.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect sparse selection and verify required task inputs exist.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
