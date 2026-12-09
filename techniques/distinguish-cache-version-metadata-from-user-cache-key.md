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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare cache metadata across controlled runs.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
