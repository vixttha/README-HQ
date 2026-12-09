<!-- catalog
{
  "title": "Escape literal table delimiter in inline content",
  "summary": "Escape or replace the delimiter in a renderer-compatible way; move complex expressions out of the table.",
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
  "use_when": "A comparison cell contains syntax with a vertical bar."
}
-->

# Escape literal table delimiter in inline content

**Use when.** A comparison cell contains syntax with a vertical bar.

**Problem.** The renderer interprets the literal delimiter as a new column.

**Practice.** Escape or replace the delimiter in a renderer-compatible way; move complex expressions out of the table.

**Example (illustrative).** A command with a literal pipe is shown outside a wide comparison matrix.

**Limits.** Render on each intended Markdown host. Anchor IDs, extension syntax, table escaping and line breaks vary by renderer; preserve essential text and links in a portable form. The example is illustrative, not an executed result.

**Result to check.** Render the table and verify its column count and copied example.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
