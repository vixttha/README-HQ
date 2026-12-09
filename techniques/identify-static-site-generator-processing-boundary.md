<!-- catalog
{
  "title": "Identify static site generator processing boundary",
  "summary": "State which content is processed and which is copied directly by the supported build.",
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
  "use_when": "A host transforms Markdown or other source files during publication."
}
-->

# Identify static site generator processing boundary

**Use when.** A host transforms Markdown or other source files during publication.

**Problem.** A maintainer may expect source markup to be transformed when the configured route copies static output instead.

**Practice.** State which content is processed and which is copied directly by the supported build.

**Example (illustrative).** An authored page is transformed while a static image is copied.

**Limits.** Do not assume every source file is processed or copied. Avoid unsupported plugins and do not include private fixture material in public deployment artifacts. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual generator, configuration and source mode. Build a small fixture containing a front-matter page and a static asset; compare the output inventory and rendered content to the stated processing boundary.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/creating-a-github-pages-site.md#static-site-generators). Branch publication uses Jekyll by default; an alternate generator can use custom Actions or prebuilt static files with .nojekyll. Source mechanism inspected; target execution and README adoption remain unverified.
