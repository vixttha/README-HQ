<!-- catalog
{
  "title": "Explain recursive submodule initialization",
  "summary": "Identify whether the documented setup requires nested dependencies and the supported initialization route.",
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
  "use_when": "A dependency contains further submodules."
}
-->

# Explain recursive submodule initialization

**Use when.** A dependency contains further submodules.

**Problem.** Initializing only top-level submodules can leave nested dependencies missing from a fresh checkout.

**Practice.** Identify whether the documented setup requires nested dependencies and the supported initialization route.

**Example (illustrative).** A fixture's required child resource is located inside a nested submodule.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Inspect all needed initialized child revisions before building.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
