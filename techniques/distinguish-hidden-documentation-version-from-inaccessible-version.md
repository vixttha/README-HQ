<!-- catalog
{
  "title": "Distinguish hidden documentation version from inaccessible version",
  "summary": "Label navigation visibility separately from access restrictions.",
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
  "use_when": "A hosted docs version can be hidden from navigation."
}
-->

# Distinguish hidden documentation version from inaccessible version

**Use when.** A hosted docs version can be hidden from navigation.

**Problem.** Maintainers treat hidden as equivalent to private or deleted.

**Practice.** Label navigation visibility separately from access restrictions.

**Example (illustrative).** An unlisted preview is not described as private solely because it is hidden.

**Limits.** Check the actual hosted version settings and public route. Hidden, unpublished and private are distinct; do not expose a private preview or assume a branch name equals its URL slug. The example is illustrative, not an executed result.

**Result to check.** Check its visibility and access settings using a test version.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/versions.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
