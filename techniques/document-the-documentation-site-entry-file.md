<!-- catalog
{
  "title": "Document the documentation site entry file",
  "summary": "Name the actual expected entry file in the configured source rather than assuming a root README wins.",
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
  "use_when": "A host selects among possible landing files."
}
-->

# Document the documentation site entry file

**Use when.** A host selects among possible landing files.

**Problem.** A root README may be edited while the actual site starts from another configured file.

**Practice.** Name the actual expected entry file in the configured source rather than assuming a root README wins.

**Example (illustrative).** The publication source has its own index page.

**Limits.** Do not generalize repository README selection rules to site generation. Multiple candidate files, themes and build outputs can alter the effective entry. The example is illustrative, not an executed result.

**Result to check.** Inspect the configured source mode and its top-level entry file. In a trusted fixture, compare the generated entry page and title with the expected document; for a workflow-based site inspect the artifact root.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/creating-a-github-pages-site.md#creating-your-site). GitHub Pages identifies supported entry files at the top of the configured source folder or deployed artifact. Source mechanism inspected; target execution and README adoption remain unverified.
