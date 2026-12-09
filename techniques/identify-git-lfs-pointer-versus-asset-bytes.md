<!-- catalog
{
  "title": "Identify Git LFS pointer versus asset bytes",
  "summary": "Explain how to recognize the pointer and retrieve the authorized actual object.",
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
  "use_when": "A tracked large asset may be represented by a pointer file."
}
-->

# Identify Git LFS pointer versus asset bytes

**Use when.** A tracked large asset may be represented by a pointer file.

**Problem.** A tracked large asset may be represented by a pointer file. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain how to recognize the pointer and retrieve the authorized actual object.

**Example (illustrative).** A model asset pointer is not a runnable model file.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the retrieved fixture and confirm expected object identity.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
