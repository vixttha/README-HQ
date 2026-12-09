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

**Problem.** A valid page may not be served at the site's entry URL if the generator or host expects a different entry file.

**Practice.** Name the actual expected entry file in the configured source rather than assuming a root README wins.

**Example (illustrative).** The publication source has its own index page.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Inspect the built site root and confirm the intended landing content.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
