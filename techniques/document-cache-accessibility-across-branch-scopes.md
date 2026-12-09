<!-- catalog
{
  "title": "Document cache accessibility across branch scopes",
  "summary": "State applicable cache visibility for the intended workflow event.",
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
  "use_when": "Workflow caches follow repository and branch access rules."
}
-->

# Document cache accessibility across branch scopes

**Use when.** Workflow caches follow repository and branch access rules.

**Problem.** Readers assume any branch can restore every cache.

**Practice.** State applicable cache visibility for the intended workflow event.

**Example (illustrative).** A feature branch can use an eligible default-branch cache.

**Limits.** Match the workflow event, cache scope, paths and compatibility rules. A cache hit is not a proof of exact dependency resolution; a cold run must remain supported. The example is illustrative, not an executed result.

**Result to check.** Observe a test run's restore result.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
