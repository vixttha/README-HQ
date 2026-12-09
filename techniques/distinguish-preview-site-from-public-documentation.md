<!-- catalog
{
  "title": "Distinguish preview site from public documentation",
  "summary": "Label preview and production destinations and the source revision each represents.",
  "tasks": [
    "navigation",
    "demo"
  ],
  "tags": [
    "docs-publication",
    "research-expansion",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A change is available in a preview environment before publication."
}
-->

# Distinguish preview site from public documentation

**Use when.** A change is available in a preview environment before publication.

**Problem.** A preview build may be mistaken for the canonical live version when the two destinations are not labeled.

**Practice.** Label preview and production destinations and the source revision each represents.

**Example (illustrative).** A draft documentation build has a preview URL, not an official published release.

**Limits.** GitHub Pages does not automatically furnish per-PR preview sites. Only describe preview mechanisms the project actually configures; do not equate a passing preview with production publication. The example is illustrative, not an executed result.

**Result to check.** Inspect the project's actual preview and production triggers and URLs. Compare a fixture build's source SHA and deployment state with the public site's recorded revision, without changing either destination.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.md). The documented workflow separates pull-request build activity from deployment on an authorized branch. Source mechanism inspected; target execution and README adoption remain unverified.
