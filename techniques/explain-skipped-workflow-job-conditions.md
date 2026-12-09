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

**Limits.** A skipped job may appear nonblocking in an aggregate status; it is not proof of the skipped operation. The example is illustrative, not an executed result.

**Result to check.** Record the job condition, evaluated event context and observed conclusion for applicable and inapplicable fixture cases. Confirm the required operation actually ran before treating the check as evidence.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idif). A job condition can prevent the job from running. Live reference; target execution and README adoption remain unverified.
