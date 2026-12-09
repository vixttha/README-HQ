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

**Problem.** A preview site may display unreleased material that is not available at the public documentation URL.

**Practice.** Label preview and production destinations and the source revision each represents.

**Example (illustrative).** A draft documentation build has a preview URL, not an official published release.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Inspect both destinations and their revision identifiers.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
