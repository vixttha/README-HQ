<!-- catalog
{
  "title": "Document duplicate heading anchor disambiguation",
  "summary": "Use distinctive headings or inspect the actual generated disambiguated fragment.",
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
  "use_when": "Several headings have identical text in one document."
}
-->

# Document duplicate heading anchor disambiguation

**Use when.** Several headings have identical text in one document.

**Problem.** A navigation link lands on the first repeated heading rather than its intended section.

**Practice.** Use distinctive headings or inspect the actual generated disambiguated fragment.

**Example (illustrative).** Two configuration sections become Client configuration and Server configuration.

**Limits.** Render on each intended Markdown host. Anchor IDs, extension syntax, table escaping and line breaks vary by renderer; preserve essential text and links in a portable form. The example is illustrative, not an executed result.

**Result to check.** Follow each rendered section link and confirm its destination.

**Evidence.** [Primary research lead](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
