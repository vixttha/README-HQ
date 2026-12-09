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

**Problem.** A maintainer may update the wrong branch or folder and mistakenly conclude publication is broken.

**Practice.** State the actual configured source and avoid assuming any README change automatically updates the site.

**Example (illustrative).** A site publishes from the designated documentation folder.

**Limits.** A source setting is not a deployment witness. Do not change production settings for the inspection or assume every README is included. The example is illustrative, not an executed result.

**Result to check.** Read the actual Pages source setting or authorized deployment workflow; compare its branch, folder or artifact input with the edited file path and exact build revision.

**Evidence.** [GitHub Docs pinned source](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site.md). GitHub Pages supports a configured branch/folder or a custom Actions workflow. Source mechanism inspected; target execution and README adoption remain unverified.
