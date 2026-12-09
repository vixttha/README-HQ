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

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Check the actual required object availability in a disposable checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
