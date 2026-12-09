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

**Problem.** A checkout requires Git LFS or another object provider. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State client, network and access prerequisites separately from normal Git checkout.

**Example (illustrative).** A source clone succeeds but a large asset still requires authorized retrieval.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Check the actual required object availability in a disposable checkout.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
