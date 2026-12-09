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

**Result to check.** Render a disposable document with two repeated headings. Inspect the actual generated fragments and verify both links target their intended headings. Rename or reorder a heading and recheck the affected references.

**Evidence.** [GitHub Docs pinned section-link guidance](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax.md#section-links). GitHub appends incrementing suffixes for duplicate generated anchors; changing heading order can affect the links. Commit-pinned source; target execution and README adoption remain unverified.

**Related technique.** [separate source link fragments from site anchors](separate-source-link-fragments-from-site-anchors.md). This record deals with repeated headings colliding in one rendered document; the linked technique concerns different renderers for source browsing and generated sites.
