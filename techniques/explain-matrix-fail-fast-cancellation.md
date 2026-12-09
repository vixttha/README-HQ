<!-- catalog
{
  "title": "Explain matrix fail-fast cancellation",
  "summary": "Explain cancellation semantics and distinguish canceled entries from completed failed or passed tests.",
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
  "use_when": "A matrix can cancel remaining jobs after a failure."
}
-->

# Explain matrix fail-fast cancellation

**Use when.** A matrix can cancel remaining jobs after a failure.

**Problem.** A matrix can cancel remaining jobs after a failure. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain cancellation semantics and distinguish canceled entries from completed failed or passed tests.

**Example (illustrative).** A failing configuration cancels other outstanding entries in a fail-fast run.

**Limits.** A canceled entry has no completed test witness. Nonblocking failures may behave differently. The example is illustrative, not an executed result.

**Result to check.** Use a bounded disposable matrix fixture with a known blocking failure and compare individual conclusions. Record canceled, failed and successful configurations separately.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategyfail-fast). Fail-fast may cancel queued or running matrix jobs after a blocking failure. Live reference; target execution and README adoption remain unverified.
