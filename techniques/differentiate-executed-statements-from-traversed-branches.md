<!-- catalog
{
  "title": "Differentiate executed statements from traversed branches",
  "summary": "Label statement and branch coverage independently.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "coverage-branch",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project reports code coverage."
}
-->

# Differentiate executed statements from traversed branches

**Use when.** A project reports code coverage.

**Problem.** A line-covered conditional may have untested outcomes.

**Practice.** Label statement and branch coverage independently.

**Example (illustrative).** Both outcomes of a decision require separate inputs.

**Limits.** Use the same source revision and coverage configuration. Branch coverage, statement coverage and exclusion justification are different; coverage does not establish correctness or exhaustiveness. The example is illustrative, not an executed result.

**Result to check.** Inspect a branch report for the missing path.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/branch.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
