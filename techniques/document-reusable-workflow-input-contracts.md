<!-- catalog
{
  "title": "Document reusable workflow input contracts",
  "summary": "Link the called workflow and document required inputs, types and output meaning separately from secrets.",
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
  "use_when": "One workflow calls another with named inputs."
}
-->

# Document reusable workflow input contracts

**Use when.** One workflow calls another with named inputs.

**Problem.** One workflow calls another with named inputs. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Link the called workflow and document required inputs, types and output meaning separately from secrets.

**Example (illustrative).** A caller supplies a build-mode input and consumes a declared digest output.

**Limits.** Do not infer secret permissions or output meaning from input declarations. Avoid passing private values into test evidence. The example is illustrative, not an executed result.

**Result to check.** Inspect the called workflow at its exact revision. Test a valid fixture caller and an invalid input configuration in isolation; compare declared output names and observed values.

**Evidence.** [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onworkflow_callinputs). Called workflows declare accepted input types and separately handle secrets and outputs. Live reference; target execution and README adoption remain unverified.
