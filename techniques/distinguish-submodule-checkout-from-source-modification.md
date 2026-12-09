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

**Problem.** Checking out a submodule revision is not the same as editing or publishing its upstream source.

**Practice.** Explain the detached checkout or branch context and where authorized changes must be made.

**Example (illustrative).** Inspecting a pinned child is not an instruction to update the parent's dependency reference.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Check child status and parent gitlink before and after read-only inspection.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
