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

**Problem.** A relative submodule URL may resolve differently after a fork or remote change.

**Practice.** Explain the supported remote resolution context and authorized retrieval requirements.

**Example (illustrative).** A relative dependency URL resolves in relation to the parent's configured remote.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Inspect the resolved URL without exposing private access information.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
