<!-- catalog
{
  "title": "Document published documentation redirect expectations",
  "summary": "Identify intentionally retained redirects and distinguish them from unsupported old routes.",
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
  "use_when": "A documentation URL changes during reorganization."
}
-->

# Document published documentation redirect expectations

**Use when.** A documentation URL changes during reorganization.

**Problem.** A reader following an old link may land on an unintended page or assume every previous URL still works.

**Practice.** Identify intentionally retained redirects and distinguish them from unsupported old routes.

**Example (illustrative).** An old guide URL redirects to its current equivalent when supported.

**Limits.** Do not promise automatic redirects on every rename. Distinguish HTTP redirects, client-side navigation and missing pages; the cited generator guide is contextual, not proof of any redirect policy. The example is illustrative, not an executed result.

**Result to check.** Inventory intentionally supported historical routes and their intended destinations. Inspect configured redirect rules and test fixture HTTP or rendered redirect behavior, including one unsupported old path.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll.md#plugins). The generator supports configured plugins, but redirect behavior depends on the actual generator and deployment. Source mechanism inspected; target execution and README adoption remain unverified.
