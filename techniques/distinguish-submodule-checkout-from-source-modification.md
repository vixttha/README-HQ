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

**Result to check.** Record `git submodule status`, the child `git status --short --branch`, and parent `git diff --submodule` before and after inspection. Confirm the child revision and parent pin have not changed.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-submodule) — Update: checkout. The default checkout procedure selects the parent-recorded child commit without attaching a child branch. Mechanism inspected; README adoption and target execution remain unverified.
