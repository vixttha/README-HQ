<!-- catalog
{
  "title": "Document submodule URL resolution",
  "summary": "Explain the supported remote resolution context and authorized retrieval requirements.",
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
  "use_when": "A submodule uses a relative or configured remote URL."
}
-->

# Document submodule URL resolution

**Use when.** A submodule uses a relative or configured remote URL.

**Problem.** A submodule uses a relative or configured remote URL. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the supported remote resolution context and authorized retrieval requirements.

**Example (illustrative).** A relative dependency URL resolves in relation to the parent's configured remote.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the resolved URL without exposing private access information.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
