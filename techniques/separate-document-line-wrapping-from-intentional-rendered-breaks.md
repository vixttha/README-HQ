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

**Limits.** Render on each intended Markdown host. Anchor IDs, extension syntax, table escaping and line breaks vary by renderer; preserve essential text and links in a portable form. The example is illustrative, not an executed result.

**Result to check.** Inspect the rendered paragraph and line breaks.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
