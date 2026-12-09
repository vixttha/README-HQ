<!-- catalog
{
  "title": "Document external documentation inventory version",
  "summary": "Pin or identify the intended external docs version used by the inventory.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "sphinx-links",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Sphinx reference resolves against another project's object inventory."
}
-->

# Document external documentation inventory version

**Use when.** A Sphinx reference resolves against another project's object inventory.

**Problem.** The link resolves to an incompatible dependency version.

**Practice.** Pin or identify the intended external docs version used by the inventory.

**Example (illustrative).** A Python 3.12 example links to the matching language reference inventory.

**Limits.** Match the Sphinx extension and dependency reference versions. Check generated targets and offline inventory availability; an external link resolving today does not prove compatibility with another release. The example is illustrative, not an executed result.

**Result to check.** Build and inspect the generated external link.

**Evidence.** [Primary research lead](https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
