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

**Problem.** Editing the rendered site output instead of its source can create changes that disappear on the next build.

**Practice.** Name the actual source location, build output and public site route separately.

**Example (illustrative).** A source directory generates a static site at a different destination.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Compare the configured build input and deployed site identity.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
