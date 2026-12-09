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

**Problem.** A Git commit can retain a reference to an external object whose actual bytes are no longer available.

**Practice.** Distinguish preserved Git history from availability of the referenced large-object payload.

**Example (illustrative).** A historical pointer remains while access to its actual payload must be checked.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Retrieve the exact authorized historical object or report it unavailable.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
