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

**Result to check.** Compare a disposable checkout before and after initialization.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
