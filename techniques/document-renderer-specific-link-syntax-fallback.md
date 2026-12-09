<!-- catalog
{
  "title": "Document renderer-specific link syntax fallback",
  "summary": "Use portable explicit links for critical destinations or provide a verified fallback.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "markdown-authoring",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A README is reused on hosts with different Markdown extensions."
}
-->

# Document renderer-specific link syntax fallback

**Use when.** A README is reused on hosts with different Markdown extensions.

**Problem.** A host-specific shortcut renders as plain text elsewhere.

**Practice.** Use portable explicit links for critical destinations or provide a verified fallback.

**Example (illustrative).** A reference to an issue uses an explicit URL in the registry copy.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Render the same source on each intended host and follow the link.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
