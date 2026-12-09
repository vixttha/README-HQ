<!-- catalog
{
  "title": "Document missing submodule content symptom",
  "summary": "Name the expected empty or absent child contents and the documented initialization remedy.",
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
  "use_when": "A normal clone lacks initialized dependency files."
}
-->

# Document missing submodule content symptom

**Use when.** A normal clone lacks initialized dependency files.

**Problem.** An empty submodule directory can be mistaken for missing tracked source instead of an uninitialized dependency.

**Practice.** Name the expected empty or absent child contents and the documented initialization remedy.

**Example (illustrative).** A required dependency directory is not populated until initialization.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** In an authorized disposable checkout, compare `git submodule status -- path/to/child` before and after `git submodule update --init --checkout -- path/to/child`. Verify the expected child file and recorded commit.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-submodule) — Status; update --init. Status marks uninitialized children and update can initialize them. Mechanism inspected; README adoption and target execution remain unverified.
