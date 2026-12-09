<!-- catalog
{
  "title": "Distinguish sparse omission from missing tracked files",
  "summary": "Explain how to determine whether the file exists in the selected Git tree but is excluded locally.",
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
  "use_when": "A tracked path is absent from a sparse working directory."
}
-->

# Distinguish sparse omission from missing tracked files

**Use when.** A tracked path is absent from a sparse working directory.

**Problem.** A sparse checkout can intentionally omit tracked paths, which a reader might incorrectly treat as deleted or corrupted.

**Practice.** Explain how to determine whether the file exists in the selected Git tree but is excluded locally.

**Example (illustrative).** A file appears in the committed tree but is outside the sparse path selection.

**Limits.** Use a disposable clone or designated worktree for removal, checkout and recovery examples. Inspect uncommitted changes and shared refs before any state-changing step. The illustrative example is not an executed result.

**Result to check.** Compare committed tree identity with working directory selection.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
