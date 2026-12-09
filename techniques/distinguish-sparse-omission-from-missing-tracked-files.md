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

**Problem.** A tracked path is absent from a sparse working directory. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain how to determine whether the file exists in the selected Git tree but is excluded locally.

**Example (illustrative).** A file appears in the committed tree but is outside the sparse path selection.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare committed tree identity with working directory selection.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-worktree). Proposed documentation adaptation, not an independently executed target check.
