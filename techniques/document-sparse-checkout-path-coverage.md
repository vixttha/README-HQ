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

**Problem.** An example path may be tracked in the repository but absent from the selected sparse checkout.

**Practice.** Identify the configured sparse selection and required paths for the documented task.

**Example (illustrative).** A documentation worktree includes guides but not runtime source directories.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Inspect sparse selection and verify required task inputs exist.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
