<!-- catalog
{
  "title": "Document timeout applicability",
  "summary": "State which operation is timed out and the meaning of an incomplete result.",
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
  "use_when": "A workflow sets a time limit for a job or step."
}
-->

# Document timeout applicability

**Use when.** A workflow sets a time limit for a job or step.

**Problem.** A workflow sets a time limit for a job or step. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State which operation is timed out and the meaning of an incomplete result.

**Example (illustrative).** A long integration job stops at its configured limit; it is not a successful partial test.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect workflow limits and the actual conclusion of a timed-out fixture.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
