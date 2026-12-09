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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect recorded conclusions and identify which configurations were never completed.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
