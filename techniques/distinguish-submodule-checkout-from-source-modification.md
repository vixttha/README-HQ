<!-- catalog
{
  "title": "Distinguish submodule checkout from source modification",
  "summary": "Explain the detached checkout or branch context and where authorized changes must be made.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "git-dependencies",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A reader opens a submodule at a recorded revision."
}
-->

# Distinguish submodule checkout from source modification

**Use when.** A reader opens a submodule at a recorded revision.

**Problem.** A reader opens a submodule at a recorded revision. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the detached checkout or branch context and where authorized changes must be made.

**Example (illustrative).** Inspecting a pinned child is not an instruction to update the parent's dependency reference.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Check child status and parent gitlink before and after read-only inspection.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
