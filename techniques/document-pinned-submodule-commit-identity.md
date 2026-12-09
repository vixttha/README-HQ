<!-- catalog
{
  "title": "Document pinned submodule commit identity",
  "summary": "Name the recorded submodule commit and distinguish it from the dependency's default branch.",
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
  "use_when": "A repository includes a submodule dependency."
}
-->

# Document pinned submodule commit identity

**Use when.** A repository includes a submodule dependency.

**Problem.** A submodule branch name may move independently from the exact commit recorded by its parent repository.

**Practice.** Name the recorded submodule commit and distinguish it from the dependency's default branch.

**Example (illustrative).** A parent revision expects a particular child commit.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Compare `git ls-tree HEAD -- path/to/child`, `git submodule status --cached -- path/to/child`, and `git -C path/to/child rev-parse HEAD`; distinguish a staged parent pin from the committed pin.

**Evidence.** [Git manual, live reference](https://git-scm.com/docs/git-submodule) — Status --cached. The cached status reports the recorded child commit rather than the child's current checkout. Mechanism inspected; README adoption and target execution remain unverified.
