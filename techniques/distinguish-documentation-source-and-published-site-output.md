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

**Problem.** A repository builds a separate documentation website. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual source location, build output and public site route separately.

**Example (illustrative).** A source directory generates a static site at a different destination.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the configured build input and deployed site identity.

**Evidence.** [Primary research lead](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Proposed documentation adaptation, not an independently executed target check.
