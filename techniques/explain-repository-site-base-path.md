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

**Problem.** A documentation website lives below a repository-specific URL prefix. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Document the actual base path and avoid examples that assume root deployment.

**Example (illustrative).** A fixture link works under the project's published path rather than only localhost root.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Open the deployed or accurately configured preview path.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
