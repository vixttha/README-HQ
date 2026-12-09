<!-- catalog
{
  "title": "Document workflow trigger event coverage",
  "summary": "State actual triggers and distinguish a push result from a pull-request or manual result.",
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
  "use_when": "A CI check runs only for selected events."
}
-->

# Document workflow trigger event coverage

**Use when.** A CI check runs only for selected events.

**Problem.** A CI check runs only for selected events. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State actual triggers and distinguish a push result from a pull-request or manual result.

**Example (illustrative).** A release-validation workflow runs on selected events, not every commit.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare workflow event filters with a recorded run.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
