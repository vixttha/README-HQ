<!-- catalog
{
  "title": "Publish cache eviction tolerance",
  "summary": "Document a complete cold-build path and cache as optimization.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "actions-cache",
    "research-expansion",
    "expansion-v0110",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Shared caches can disappear."
}
-->

# Publish cache eviction tolerance

**Use when.** Shared caches can disappear.

**Problem.** Build instructions depend on cached state as if it were permanent.

**Practice.** Document a complete cold-build path and cache as optimization.

**Example (illustrative).** A new runner installs dependencies when no cache exists.

**Limits.** Match the workflow event, cache scope, paths and compatibility rules. A cache hit is not a proof of exact dependency resolution; a cold run must remain supported. The example is illustrative, not an executed result.

**Result to check.** Run the workflow without a cache.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
