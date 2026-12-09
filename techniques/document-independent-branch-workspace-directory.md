<!-- catalog
{
  "title": "Document an independent branch workspace directory",
  "summary": "List actual project-local branch destinations, their roles and lifecycle status. Keep independent tools distinct from runtime dependencies and exclude temporary or retired branches from active navi...",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "bnai"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "A repository has durable branch-local development tools or knowledge workspaces."
}
-->

# Document an independent branch workspace directory

**Use when.** A repository has durable branch-local development tools or knowledge workspaces.

**Problem.** A repository has durable branch-local development tools or knowledge workspaces. Readers may otherwise misinterpret the actual state or scope.

**Practice.** List actual project-local branch destinations, their roles and lifecycle status. Keep independent tools distinct from runtime dependencies and exclude temporary or retired branches from active navigation.

**Example.** The pinned README HQ homepage lists named BNAI tools, their direct branch links and responsibilities.

**Limits.** Apply only if the target implements the described behavior. Keep private data and credentials out of public examples.

**Result to check.** Enumerate actual branch refs and compare all directory links and roles; do not infer write authority.

**Evidence.** [README HQ homepage, BNAI directory](https://github.com/vixttha/README-HQ/blob/1f2bd364b698f9f144500a6be3dc937714105e41/README.md#bnai-branch-tools) Source inspection only; no independent reader-outcome test.
