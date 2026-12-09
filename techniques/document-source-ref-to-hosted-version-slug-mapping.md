<!-- catalog
{
  "title": "Document source ref to hosted version slug mapping",
  "summary": "Map the source ref to its published version slug.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "readthedocs-versioning",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A hosted version has a URL slug that may differ from the Git ref."
}
-->

# Document source ref to hosted version slug mapping

**Use when.** A hosted version has a URL slug that may differ from the Git ref.

**Problem.** Readers construct links from branch names that are not valid publication URLs.

**Practice.** Map the source ref to its published version slug.

**Example (illustrative).** A maintenance branch has a short hosted version route.

**Limits.** Check the actual hosted version settings and public route. Hidden, unpublished and private are distinct; do not expose a private preview or assume a branch name equals its URL slug. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual version URL and matching source identity.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/versions.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
