<!-- catalog
{
  "title": "Document allowed-failure matrix entries",
  "summary": "Name nonblocking combinations and distinguish their individual result from the overall workflow conclusion.",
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
  "use_when": "A matrix intentionally permits selected experimental jobs to fail."
}
-->

# Document allowed-failure matrix entries

**Use when.** A matrix intentionally permits selected experimental jobs to fail.

**Problem.** A matrix intentionally permits selected experimental jobs to fail. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name nonblocking combinations and distinguish their individual result from the overall workflow conclusion.

**Example (illustrative).** An experimental platform may fail while mandatory platforms pass.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect actual matrix job conclusions rather than only the aggregate status.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
