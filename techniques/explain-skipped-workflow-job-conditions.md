<!-- catalog
{
  "title": "Explain skipped workflow job conditions",
  "summary": "State what conditions make the job applicable and do not treat skipped as proof of successful execution.",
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
  "use_when": "A workflow has conditional jobs that may not run."
}
-->

# Explain skipped workflow job conditions

**Use when.** A workflow has conditional jobs that may not run.

**Problem.** A workflow has conditional jobs that may not run. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State what conditions make the job applicable and do not treat skipped as proof of successful execution.

**Example (illustrative).** A publication job is skipped on a normal pull request.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare the event and job condition with the recorded skipped result.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
