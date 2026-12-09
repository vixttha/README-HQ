<!-- catalog
{
  "title": "Document documentation plugin ordering dependency",
  "summary": "Identify only order dependencies that affect the published result.",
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
  "use_when": "A site uses multiple content-processing plugins."
}
-->

# Document documentation plugin ordering dependency

**Use when.** A site uses multiple content-processing plugins.

**Problem.** A plugin receives content before a required transformation or receives altered output.

**Practice.** Identify only order dependencies that affect the published result.

**Example (illustrative).** A reference generator runs before the plugin consuming its generated pages.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Build the fixture and inspect the expected generated page.

**Evidence.** [Primary research lead](https://www.mkdocs.org/user-guide/configuration/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
