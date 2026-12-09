<!-- catalog
{
  "title": "Explain repository site base path",
  "summary": "Document the actual base path and avoid examples that assume root deployment.",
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
  "use_when": "A documentation website lives below a repository-specific URL prefix."
}
-->

# Explain repository site base path

**Use when.** A documentation website lives below a repository-specific URL prefix.

**Problem.** Root-relative links may work in a local preview but fail under the published project prefix.

**Practice.** Document the actual base path and avoid examples that assume root deployment.

**Example (illustrative).** A fixture link works under the project's published path rather than only localhost root.

**Limits.** Custom domains and account sites can have different base paths. Do not blindly prepend the repository name or assume all absolute links are incorrect. The example is illustrative, not an executed result.

**Result to check.** Build a disposable fixture with the actual project-site base path; resolve one stylesheet, internal page and image from the expected deployed URL prefix. Inspect the generator's emitted references.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/creating-a-github-pages-site.md#static-site-generators). A project site can be served under a repository-name path rather than the domain root. Source mechanism inspected; target execution and README adoption remain unverified.
