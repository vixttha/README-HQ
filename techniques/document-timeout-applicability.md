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

**Limits.** Timeout is not proof of product failure or success. Do not lengthen operational limits or retry live side effects merely to obtain a green result. The example is illustrative, not an executed result.

**Result to check.** Record the effective job and step timeout settings and the precise operation bounded by each. In a short synthetic timeout fixture, compare the actual job and step conclusions with the expected incomplete result.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes). Job and step timeout controls have different scopes. Live reference; target execution and README adoption remain unverified.
