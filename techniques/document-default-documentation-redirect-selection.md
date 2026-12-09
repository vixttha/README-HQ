<!-- catalog
{
  "title": "Document default documentation redirect selection",
  "summary": "State which version alias the root currently selects and offer explicit version links.",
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
  "use_when": "A hosted docs root redirects to a configured version."
}
-->

# Document default documentation redirect selection

**Use when.** A hosted docs root redirects to a configured version.

**Problem.** Readers assume the root URL represents the latest production release.

**Practice.** State which version alias the root currently selects and offer explicit version links.

**Example (illustrative).** The root leads to stable while development readers use latest explicitly.

**Limits.** Check the actual hosted version settings and public route. Hidden, unpublished and private are distinct; do not expose a private preview or assume a branch name equals its URL slug. The example is illustrative, not an executed result.

**Result to check.** Open the root and inspect its final version route.

**Evidence.** [Primary research lead](https://docs.readthedocs.com/platform/stable/versions.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
