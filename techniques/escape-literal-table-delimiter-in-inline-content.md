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

**Limits.** Table parsing and code-span handling vary by host. Move complex commands outside a table if their copied text changes. This proposed check is not execution evidence.

**Result to check.** Render a two-column table with an escaped pipe in a cell; count cells and compare the displayed and copied text.

**Evidence.** [Inspected pinned documentation](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables.md#L72-L81). GitHub documents escaping a literal pipe within a cell with a backslash. Target-specific effectiveness remains unverified.
