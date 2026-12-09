<!-- catalog
{
  "title": "Distinguish matrix parallel limit from total job count",
  "summary": "Document total planned jobs separately from concurrency.",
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
  "use_when": "A workflow constrains concurrent matrix jobs."
}
-->

# Distinguish matrix parallel limit from total job count

**Use when.** A workflow constrains concurrent matrix jobs.

**Problem.** Readers interpret the limit as skipping combinations.

**Practice.** Document total planned jobs separately from concurrency.

**Example (illustrative).** Six jobs run with two concurrent slots.

**Limits.** Inspect the generated job list and each actual result. Matrix declarations, parallel limits and aggregate status do not prove every intended combination ran. The example is illustrative, not an executed result.

**Result to check.** Inspect all completed job identities.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
