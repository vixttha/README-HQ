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

**Limits.** A downstream skipped job is not a successful execution. Job dependency order is distinct from steps within a job. The example is illustrative, not an executed result.

**Result to check.** Inspect the needs graph, then compare start order and job conclusions in a small fixture with successful and failing prerequisites. Verify the actual behavior of any explicit condition overrides.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds). Named job dependencies and conditions determine whether downstream jobs can run. Live reference; target execution and README adoption remain unverified.
