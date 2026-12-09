<!-- catalog
{
  "title": "Document coverage context retention when merging",
  "summary": "Describe retained labels and compatible collection settings.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "coverage-context",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Multiple coverage datasets are combined."
}
-->

# Document coverage context retention when merging

**Use when.** Multiple coverage datasets are combined.

**Problem.** Maintainers assume combining erases attribution.

**Practice.** Describe retained labels and compatible collection settings.

**Example (illustrative).** Linux and Windows reports preserve their run contexts.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Combine sample data and inspect both labels.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/contexts.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
