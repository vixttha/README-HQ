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

**Problem.** A normal clone lacks initialized dependency files. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the expected empty or absent child contents and the documented initialization remedy.

**Example (illustrative).** A required dependency directory is not populated until initialization.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare a disposable checkout before and after initialization.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
