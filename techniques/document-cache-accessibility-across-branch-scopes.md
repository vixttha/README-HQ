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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Observe a test run's restore result.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
