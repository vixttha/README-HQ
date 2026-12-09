<!-- catalog
{
  "title": "Distinguish site navigation omission from file absence",
  "summary": "Explain whether pages outside the tree are built and identify how they are reached.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "mkdocs-navigation",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A documentation generator uses an explicit navigation tree."
}
-->

# Distinguish site navigation omission from file absence

**Use when.** A documentation generator uses an explicit navigation tree.

**Problem.** Readers believe an unlisted page was never published.

**Practice.** Explain whether pages outside the tree are built and identify how they are reached.

**Example (illustrative).** An internal reference page is linked from a guide but excluded from top navigation.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Build the site and verify both the page URL and menu behavior.

**Evidence.** [Primary research lead](https://www.mkdocs.org/user-guide/configuration/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
