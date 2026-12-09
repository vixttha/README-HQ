<!-- catalog
{
  "title": "Separate document line wrapping from intentional rendered breaks",
  "summary": "Use paragraphs for separate ideas and intentional line-break syntax only where needed.",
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
  "use_when": "Markdown source is wrapped for editing."
}
-->

# Separate document line wrapping from intentional rendered breaks

**Use when.** Markdown source is wrapped for editing.

**Problem.** Readers expect source line endings to create visible line breaks everywhere.

**Practice.** Use paragraphs for separate ideas and intentional line-break syntax only where needed.

**Example (illustrative).** An address-like multiline example renders with deliberate breaks rather than source wrapping alone.

**Limits.** Formatters may strip trailing whitespace and hosts may filter HTML. Use paragraphs for semantic separation. This proposed check is not execution evidence.

**Result to check.** Render the same source lines in a README fixture with ordinary wrapping and documented hard-break syntax; compare displayed output.

**Evidence.** [Inspected pinned documentation](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md#line-breaks). GitHub distinguishes newline handling in comments from Markdown files, where intentional hard breaks require explicit syntax. Target-specific effectiveness remains unverified.
