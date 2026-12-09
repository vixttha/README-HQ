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

**Problem.** A repository includes a submodule dependency. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the recorded submodule commit and distinguish it from the dependency's default branch.

**Example (illustrative).** A parent revision expects a particular child commit.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the recorded gitlink and initialized child checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
