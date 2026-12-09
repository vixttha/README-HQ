<!-- catalog
{
  "title": "Explain branch report missing destination notation",
  "summary": "Describe how to read a missing edge and map it to behavior.",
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
  "use_when": "A branch report identifies source and destination lines."
}
-->

# Explain branch report missing destination notation

**Use when.** A branch report identifies source and destination lines.

**Problem.** Readers interpret the missing destination as an uncovered statement only.

**Practice.** Describe how to read a missing edge and map it to behavior.

**Example (illustrative).** A decision never reaches its alternate return.

**Limits.** Use the same source revision and coverage configuration. Branch coverage, statement coverage and exclusion justification are different; coverage does not establish correctness or exhaustiveness. The example is illustrative, not an executed result.

**Result to check.** Create a fixture that traverses the missing edge.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/branch.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
