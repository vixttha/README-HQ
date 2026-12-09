<!-- catalog
{
  "title": "Identify matrix independent job output ambiguity",
  "summary": "Describe distinct output naming or per-job artifact strategy.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "actions-matrix",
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
  "use_when": "Multiple matrix jobs publish output values."
}
-->

# Identify matrix independent job output ambiguity

**Use when.** Multiple matrix jobs publish output values.

**Problem.** Consumers expect one unspecified job's value to represent every result.

**Practice.** Describe distinct output naming or per-job artifact strategy.

**Example (illustrative).** Each platform uploads its own result artifact.

**Limits.** Inspect the generated job list and each actual result. Matrix declarations, parallel limits and aggregate status do not prove every intended combination ran. The example is illustrative, not an executed result.

**Result to check.** Verify every platform result is separately identifiable.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
