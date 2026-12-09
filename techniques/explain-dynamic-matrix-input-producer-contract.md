<!-- catalog
{
  "title": "Explain dynamic matrix input producer contract",
  "summary": "Document producer output shape and consumer interpretation.",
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
  "use_when": "One job emits data used to generate another job's matrix."
}
-->

# Explain dynamic matrix input producer contract

**Use when.** One job emits data used to generate another job's matrix.

**Problem.** Readers cannot reproduce the selected test set.

**Practice.** Document producer output shape and consumer interpretation.

**Example (illustrative).** A discovery job emits supported fixture names.

**Limits.** Inspect the generated job list and each actual result. Matrix declarations, parallel limits and aggregate status do not prove every intended combination ran. The example is illustrative, not an executed result.

**Result to check.** Inspect the emitted JSON and generated jobs.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
