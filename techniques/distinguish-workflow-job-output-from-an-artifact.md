<!-- catalog
{
  "title": "Distinguish workflow job output from an artifact",
  "summary": "Name which results are short job outputs and which are uploaded artifacts with separate retrieval.",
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
  "use_when": "A downstream workflow consumes values or retained files."
}
-->

# Distinguish workflow job output from an artifact

**Use when.** A downstream workflow consumes values or retained files.

**Problem.** A downstream workflow consumes values or retained files. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name which results are short job outputs and which are uploaded artifacts with separate retrieval.

**Example (illustrative).** A digest is passed as an output while a binary is retained as an artifact.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect how a downstream job accesses each documented result.

**Evidence.** [Primary research lead](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
