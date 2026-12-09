<!-- catalog
{
  "title": "Explain cache save after successful job boundary",
  "summary": "Describe the configured save mechanism and success conditions.",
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
  "use_when": "A workflow restores and later saves dependencies."
}
-->

# Explain cache save after successful job boundary

**Use when.** A workflow restores and later saves dependencies.

**Problem.** Readers expect a failed job to publish a normal cache.

**Practice.** Describe the configured save mechanism and success conditions.

**Example (illustrative).** A failed fixture does not complete its normal cache-save path.

**Limits.** Match the workflow event, cache scope, paths and compatibility rules. A cache hit is not a proof of exact dependency resolution; a cold run must remain supported. The example is illustrative, not an executed result.

**Result to check.** Inspect save logs on successful and failed runs.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
