<!-- catalog
{
  "title": "Document environment activation identity in examples",
  "summary": "Name the intended environment and include a small interpreter or package identity check.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "conda-environments",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A machine contains multiple Conda environments."
}
-->

# Document environment activation identity in examples

**Use when.** A machine contains multiple Conda environments.

**Problem.** A reader executes commands in a different environment from the one created.

**Practice.** Name the intended environment and include a small interpreter or package identity check.

**Example (illustrative).** The reader activates analysis-demo before running the fixture.

**Limits.** Use the actual platform and solver/export format. Portable direct dependencies and exact platform-specific resolved inventories serve different reproducibility purposes. The example is illustrative, not an executed result.

**Result to check.** Inspect active environment and interpreter path.

**Evidence.** [Primary research lead](https://docs.conda.io/projects/conda/en/stable/commands/env/export.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
