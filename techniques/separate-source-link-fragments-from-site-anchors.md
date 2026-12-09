<!-- catalog
{
  "title": "Separate source link fragments from site anchors",
  "summary": "Use links appropriate to the actual rendered destination and verify the selected section.",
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
  "use_when": "A site renderer can generate different heading identifiers."
}
-->

# Separate source link fragments from site anchors

**Use when.** A site renderer can generate different heading identifiers.

**Problem.** A source Markdown fragment may not match the anchor emitted by the published site renderer.

**Practice.** Use links appropriate to the actual rendered destination and verify the selected section.

**Example (illustrative).** A repository heading link differs from the generated site's anchor.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Follow both documented links and inspect their resolved sections.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
