<!-- catalog
{
  "title": "Distinguish cache version metadata from user cache key",
  "summary": "Document relevant path and compression compatibility boundaries.",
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
  "use_when": "Cache compatibility depends on more than the visible key."
}
-->

# Distinguish cache version metadata from user cache key

**Use when.** Cache compatibility depends on more than the visible key.

**Problem.** Readers cannot explain same-key restore misses.

**Practice.** Document relevant path and compression compatibility boundaries.

**Example (illustrative).** A changed cached path may produce a different cache version.

**Limits.** Match the workflow event, cache scope, paths and compatibility rules. A cache hit is not a proof of exact dependency resolution; a cold run must remain supported. The example is illustrative, not an executed result.

**Result to check.** Compare cache metadata across controlled runs.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
