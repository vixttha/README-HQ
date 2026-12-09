<!-- catalog
{
  "title": "Document large-object retrieval requirements",
  "summary": "State client, network and access prerequisites separately from normal Git checkout.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "git-dependencies",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A checkout requires Git LFS or another object provider."
}
-->

# Document large-object retrieval requirements

**Use when.** A checkout requires Git LFS or another object provider.

**Problem.** A clone containing only pointer files cannot run a project that needs the corresponding large asset bytes.

**Practice.** State client, network and access prerequisites separately from normal Git checkout.

**Example (illustrative).** A source clone succeeds but a large asset still requires authorized retrieval.

**Limits.** Document client setup, network and authorized access independently. Do not fetch large assets without checking storage, bandwidth and cost limits. The example is illustrative, not an executed result.

**Result to check.** In an authorized disposable clone, record `git lfs version`, the selected revision and required paths. Use the documented retrieval route, then validate required file sizes and SHA-256 identities against the committed pointers before attempting the task.

**Evidence.** [GitHub LFS installation and pointer storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/installing-git-large-file-storage) — The LFS client is a separate prerequisite; [pointer storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) and [host quotas](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) affect whether a clone can materialize assets. Live reference reviewed; target execution and README adoption remain unverified.
