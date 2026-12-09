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

**Problem.** A Git LFS pointer is metadata identifying an external object, not the model, image or other asset itself.

**Practice.** Explain how to recognize the pointer and retrieve the authorized actual object.

**Example (illustrative).** A model asset pointer is not a runnable model file.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Inspect the retrieved fixture and confirm expected object identity.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
