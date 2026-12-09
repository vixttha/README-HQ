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

**Problem.** A dependency contains further submodules. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify whether the documented setup requires nested dependencies and the supported initialization route.

**Example (illustrative).** A fixture's required child resource is located inside a nested submodule.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect all needed initialized child revisions before building.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
