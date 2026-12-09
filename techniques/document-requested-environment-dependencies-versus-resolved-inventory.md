<!-- catalog
{
  "title": "Document requested environment dependencies versus resolved inventory",
  "summary": "Label the maintained direct requirements separately from the solved inventory.",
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
  "use_when": "An environment export contains transitive and platform-specific packages."
}
-->

# Document requested environment dependencies versus resolved inventory

**Use when.** An environment export contains transitive and platform-specific packages.

**Problem.** Maintainers cannot tell which packages were deliberately requested.

**Practice.** Label the maintained direct requirements separately from the solved inventory.

**Example (illustrative).** A concise environment definition lists direct analysis tools while an exact export records the complete solve.

**Limits.** Use the actual platform and solver/export format. Portable direct dependencies and exact platform-specific resolved inventories serve different reproducibility purposes. The example is illustrative, not an executed result.

**Result to check.** Compare the declared and resolved package lists.

**Evidence.** [Primary research lead](https://docs.conda.io/projects/conda/en/stable/commands/env/export.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
