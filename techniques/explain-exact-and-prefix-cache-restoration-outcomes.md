<!-- catalog
{
  "title": "Explain exact and prefix cache restoration outcomes",
  "summary": "Label exact hit, fallback and miss separately.",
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
  "use_when": "A workflow uses primary and fallback cache keys."
}
-->

# Explain exact and prefix cache restoration outcomes

**Use when.** A workflow uses primary and fallback cache keys.

**Problem.** Readers treat a fallback restore as an exact dependency match.

**Practice.** Label exact hit, fallback and miss separately.

**Example (illustrative).** A changed lockfile restores an older prefix cache.

**Limits.** Match the workflow event, cache scope, paths and compatibility rules. A cache hit is not a proof of exact dependency resolution; a cold run must remain supported. The example is illustrative, not an executed result.

**Result to check.** Inspect cache logs and complete dependency installation.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
