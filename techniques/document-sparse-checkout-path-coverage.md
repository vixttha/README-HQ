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

**Result to check.** List the selection with `git sparse-checkout list`, enumerate the files required by the documented task, and verify that each is present and readable before attempting the task. Record omissions separately.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-sparse-checkout) — Commands: list and set. The list command exposes the configured sparse directories or patterns. Mechanism inspected; README adoption and target execution remain unverified.
