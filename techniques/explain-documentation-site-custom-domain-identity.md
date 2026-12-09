<!-- catalog
{
  "title": "Explain documentation site custom domain identity",
  "summary": "Name the authorized canonical domain and distinguish repository browsing from the published site.",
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
  "use_when": "A site has a custom domain separate from its repository URL."
}
-->

# Explain documentation site custom domain identity

**Use when.** A site has a custom domain separate from its repository URL.

**Problem.** A custom domain can route to a different deployment than the repository's default hosting URL.

**Practice.** Name the authorized canonical domain and distinguish repository browsing from the published site.

**Example (illustrative).** A reader follows the documented custom-domain documentation route.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Inspect the actual domain configuration and public landing page.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
