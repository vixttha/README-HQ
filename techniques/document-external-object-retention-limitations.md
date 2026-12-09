<!-- catalog
{
  "title": "Document external object retention limitations",
  "summary": "Distinguish preserved Git history from availability of the referenced large-object payload.",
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
  "use_when": "A revision may reference externally stored large objects."
}
-->

# Document external object retention limitations

**Use when.** A revision may reference externally stored large objects.

**Problem.** A revision may reference externally stored large objects. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Distinguish preserved Git history from availability of the referenced large-object payload.

**Example (illustrative).** A historical pointer remains while access to its actual payload must be checked.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Retrieve the exact authorized historical object or report it unavailable.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
