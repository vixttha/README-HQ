<!-- catalog
{
  "title": "Document matrix include expansion effects",
  "summary": "Publish the resulting intended matrix and include semantics.",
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
  "use_when": "A workflow augments generated job combinations."
}
-->

# Document matrix include expansion effects

**Use when.** A workflow augments generated job combinations.

**Problem.** Readers cannot infer which jobs are added or modified.

**Practice.** Publish the resulting intended matrix and include semantics.

**Example (illustrative).** An experimental job adds a special toolchain pair.

**Limits.** Inspect the generated job list and each actual result. Matrix declarations, parallel limits and aggregate status do not prove every intended combination ran. The example is illustrative, not an executed result.

**Result to check.** Compare generated jobs with the matrix.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
