<!-- catalog
{
  "title": "Document the selected documentation publication source",
  "summary": "State the actual configured source and avoid assuming any README change automatically updates the site.",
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
  "use_when": "A host can publish from different branches or folders."
}
-->

# Document the selected documentation publication source

**Use when.** A host can publish from different branches or folders.

**Problem.** Publishing from the wrong branch or directory can expose obsolete or unintended documentation.

**Practice.** State the actual configured source and avoid assuming any README change automatically updates the site.

**Example (illustrative).** A site publishes from the designated documentation folder.

**Limits.** Check the published host, source ref and renderer, not only local Markdown. Avoid changing production DNS or deployment state to demonstrate a disposable documentation fixture. The illustrative example is not an executed result.

**Result to check.** Inspect the configured source and the relevant deployment result.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
