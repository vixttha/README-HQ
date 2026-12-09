<!-- catalog
{
  "title": "Explain workflow path filter applicability",
  "summary": "Name the path filters and explain when absence of a run is expected rather than success.",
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
  "use_when": "A CI job may not run for changes outside selected paths."
}
-->

# Explain workflow path filter applicability

**Use when.** A CI job may not run for changes outside selected paths.

**Problem.** A CI job may not run for changes outside selected paths. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the path filters and explain when absence of a run is expected rather than success.

**Example (illustrative).** A documentation-only change may not trigger a runtime-specific workflow.

**Limits.** Diff limits, event type and branch filters affect eligibility. Avoid treating a missing run as successful validation. The example is illustrative, not an executed result.

**Result to check.** Compare a synthetic matching change and a nonmatching change with the declared event filters and actual run history. Record absence of a run as nonexecution rather than a pass.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore). Path and branch filters govern event eligibility; path-pattern order matters. Live reference; target execution and README adoption remain unverified.
