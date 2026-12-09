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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect fixture changes inside and outside the documented filter.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
