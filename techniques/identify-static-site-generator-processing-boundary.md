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

**Problem.** Markup or assets that work in the source repository may be transformed or omitted by the static-site generator.

**Practice.** State which content is processed and which is copied directly by the supported build.

**Example (illustrative).** An authored page is transformed while a static image is copied.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Inspect generated output for a representative page and asset.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
