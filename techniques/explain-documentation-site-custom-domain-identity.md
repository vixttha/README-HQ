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

**Problem.** Readers may confuse a repository URL, inherited account domain or independently configured site domain.

**Practice.** Name the authorized canonical domain and distinguish repository browsing from the published site.

**Example (illustrative).** A reader follows the documented custom-domain documentation route.

**Limits.** Do not modify DNS, claim control of an unverified domain or disclose private domain configuration. A configured name alone does not establish a working HTTPS site. The example is illustrative, not an executed result.

**Result to check.** Read the actual authorized domain setting, verify the intended public URL and inspect its certificate and redirects read-only. Record whether the project inherits the account domain or overrides it.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages.md). Custom domains may change the public URL and can be inherited by project sites. Source mechanism inspected; target execution and README adoption remain unverified.
