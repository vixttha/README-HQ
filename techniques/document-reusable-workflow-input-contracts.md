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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare the caller values with the called workflow contract.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
