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

**Problem.** A changed redirect can send users to a different version or remove access to a previously shared guide.

**Practice.** Identify intentionally retained redirects and distinguish them from unsupported old routes.

**Example (illustrative).** An old guide URL redirects to its current equivalent when supported.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Open the old URL and verify the actual destination and status.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
