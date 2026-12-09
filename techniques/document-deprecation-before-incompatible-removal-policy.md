<!-- catalog
{
  "title": "Document deprecation before incompatible removal policy",
  "summary": "Record the deprecation release and planned replacement under project policy.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "semver",
    "research-expansion",
    "expansion-v0110",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A public feature is scheduled for removal."
}
-->

# Document deprecation before incompatible removal policy

**Use when.** A public feature is scheduled for removal.

**Problem.** Consumers miss the transition period.

**Practice.** Record the deprecation release and planned replacement under project policy.

**Example (illustrative).** An old command remains available during the documented transition.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the current help and migration route.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clauses 7 and 8 specify deprecation and incompatible change semantics for stable major versions. No target execution is asserted.
