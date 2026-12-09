<!-- catalog
{
  "title": "Distinguish documentation source and published site output",
  "summary": "Name the actual source location, build output and public site route separately.",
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
  "use_when": "A repository builds a separate documentation website."
}
-->

# Distinguish documentation source and published site output

**Use when.** A repository builds a separate documentation website.

**Problem.** A contributor can update source Markdown without establishing that the corresponding site output was built or deployed.

**Practice.** Name the actual source location, build output and public site route separately.

**Example (illustrative).** A source directory generates a static site at a different destination.

**Limits.** Source checkout, build artifact and live deployment are separate witnesses. Do not deploy publicly just to inspect output. The example is illustrative, not an executed result.

**Result to check.** For a disposable site fixture, record source revision, build-output directory, artifact inventory and configured publication route. Inspect the actual deployed revision when authorized; otherwise label the result build-only.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages.md#linking-separate-build-and-deploy-jobs). A Pages workflow may build and upload static files separately from its deploy operation. Source mechanism inspected; target execution and README adoption remain unverified.
