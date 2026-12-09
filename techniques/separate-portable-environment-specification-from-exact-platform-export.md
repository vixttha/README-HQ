<!-- catalog
{
  "title": "Separate portable environment specification from exact platform export",
  "summary": "Offer the portable environment description separately from a platform-bound explicit export.",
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
  "use_when": "A Conda environment is shared across different operating systems."
}
-->

# Separate portable environment specification from exact platform export

**Use when.** A Conda environment is shared across different operating systems.

**Problem.** Readers use an exact platform-specific package list as a universal environment file.

**Practice.** Offer the portable environment description separately from a platform-bound explicit export.

**Example (illustrative).** The project provides a cross-platform environment file and a Linux-specific exact export.

**Limits.** Use the actual platform and solver/export format. Portable direct dependencies and exact platform-specific resolved inventories serve different reproducibility purposes. The example is illustrative, not an executed result.

**Result to check.** Create environments on the claimed platforms and inspect resolved packages.

**Evidence.** [Primary research lead](https://docs.conda.io/projects/conda/en/stable/commands/env/export.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
