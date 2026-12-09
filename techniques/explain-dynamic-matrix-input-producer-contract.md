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

**Result to check.** In a disposable workflow, emit a synthetic JSON array or include-list through the named job output; inspect the consuming `fromJSON` expression, generated job identities and each actual outcome. Compare the list against the intended cases and report missing or skipped cases separately.

**Evidence.** [GitHub Docs pinned matrix guidance](https://github.com/github/docs/blob/f8cddd70cbdf4ea08e5858cb71a7ebae0634e0f6/content/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations.md). A producer output can define a downstream matrix. Commit-pinned reference; target execution and README adoption remain unverified.

**Related technique.** [show how another workflow consumes an output](show-how-another-workflow-consumes-an-output.md). The general handoff names the producer and consumer interface; a dynamic matrix additionally transforms a serialized output into the actual set of jobs.
