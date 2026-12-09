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

**Problem.** Root-relative links can break when the documentation site is hosted under a repository-specific base path.

**Practice.** Document the actual base path and avoid examples that assume root deployment.

**Example (illustrative).** A fixture link works under the project's published path rather than only localhost root.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Open the deployed or accurately configured preview path.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
