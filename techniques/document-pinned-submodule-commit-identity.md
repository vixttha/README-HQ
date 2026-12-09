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

**Result to check.** Compare the recorded gitlink and initialized child checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
