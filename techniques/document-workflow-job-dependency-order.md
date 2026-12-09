<!-- catalog
{
  "title": "Document workflow job dependency order",
  "summary": "Explain the dependency relation and conditions for a downstream job to run.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "workflow-ci",
    "research-expansion",
    "github-actions",
    "ci-cd",
    "continuous-integration",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A job waits on named prerequisite jobs."
}
-->

# Document workflow job dependency order

**Use when.** A job waits on named prerequisite jobs.

**Problem.** A job waits on named prerequisite jobs. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain the dependency relation and conditions for a downstream job to run.

**Example (illustrative).** A package job depends on a completed build job.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the workflow graph and a representative recorded run.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
