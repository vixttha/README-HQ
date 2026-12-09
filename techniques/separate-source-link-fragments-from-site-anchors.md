<!-- catalog
{
  "title": "Separate source link fragments from site anchors",
  "summary": "Use links appropriate to the actual rendered destination and verify the selected section.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "docs-publication",
    "research-expansion",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A site renderer can generate different heading identifiers."
}
-->

# Separate source link fragments from site anchors

**Use when.** A site renderer can generate different heading identifiers.

**Problem.** A heading link that works in the source browser may not target the same generated-site element.

**Practice.** Use links appropriate to the actual rendered destination and verify the selected section.

**Example (illustrative).** A repository heading link differs from the generated site's anchor.

**Limits.** The cited generator overview establishes the transformation context, not a universal anchor algorithm. Verify the actual renderer's IDs; do not assume equal fragments across themes or hosts. The example is illustrative, not an executed result.

**Result to check.** Inspect a source heading link and the generated HTML element ID for the same fixture content. Open each URL in its own intended surface and verify the selected section.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll.md). Site generation and Markdown rendering are distinct from browsing the original repository file. Source mechanism inspected; target execution and README adoption remain unverified.
