<!-- catalog
{
  "title": "Document documentation deployment failure location",
  "summary": "Link the actual documentation build evidence and identify where readers can find its current status.",
  "tasks": [
    "navigation",
    "verification"
  ],
  "tags": [
    "docs-publication",
    "research-expansion",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A site build fails independently of product runtime."
}
-->

# Document documentation deployment failure location

**Use when.** A site build fails independently of product runtime.

**Problem.** Readers may troubleshoot the product runtime when only the documentation generator or deploy step failed.

**Practice.** Link the actual documentation build evidence and identify where readers can find its current status.

**Example (illustrative).** A site deployment failure does not imply the application runtime failed.

**Limits.** Do not intentionally break a live site. A build diagnostic does not prove a production outage or successful recovery. The example is illustrative, not an executed result.

**Result to check.** Inspect a known synthetic malformed site configuration in a disposable build; identify the failed build step and diagnostic. Separately distinguish a deploy failure from a successful build, using the actual workflow status.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/setting-up-a-github-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-github-pages-sites.md). Build errors have specific diagnostics and can occur independently of product code. Source mechanism inspected; target execution and README adoption remain unverified.
