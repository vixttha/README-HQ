<!-- catalog
{
  "title": "Route path-specific maintainer ownership",
  "summary": "Link actual ownership mappings and explain the routing for a relevant file; distinguish notification from approval authority.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "governance"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Different paths have different maintainers."
}
-->

# Route path-specific maintainer ownership

**Use when.** Different paths have different maintainers.

**Problem.** Different paths have different maintainers. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Link actual ownership mappings and explain the routing for a relevant file; distinguish notification from approval authority.

**Example (illustrative).** A documentation path routes to the documented maintainer while a runtime path has another owner.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Compare the relevant path with the configured ownership mapping.

**Evidence.** Primary guidance: [owners documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners). This is a proposed README adaptation, not an independently observed reader outcome.
