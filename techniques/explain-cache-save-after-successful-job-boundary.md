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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect save logs on successful and failed runs.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
