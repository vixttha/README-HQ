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

**Limits.** A passing result on one event does not demonstrate behavior on other events or permission contexts. The example is illustrative, not an executed result.

**Result to check.** Read the workflow at the tested revision and compare actual push, pull-request or manual run metadata with the declared event/filter rules. Record the tested commit and event separately.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#on). Workflow event configuration determines the event contexts eligible to run. Live reference; target execution and README adoption remain unverified.
