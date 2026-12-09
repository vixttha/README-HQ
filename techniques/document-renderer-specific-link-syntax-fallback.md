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

**Limits.** A visible link label does not prove destination availability or access. Preserve permissions and use a full URL for external destinations. This proposed check is not execution evidence.

**Result to check.** Render a fixture with issue shorthand and an explicit link on each supported host; follow the explicit destination.

**Evidence.** [Inspected pinned documentation](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md#L115-L125). GitHub supports explicit links and automatic linking in some contexts. Do not assume that another renderer recognizes host-specific shorthand. Target-specific effectiveness remains unverified.
