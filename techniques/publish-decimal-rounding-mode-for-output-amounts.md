<!-- catalog
{
  "title": "Publish decimal rounding mode for output amounts",
  "summary": "Specify the project's rounding mode and output scale.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "decimal-arithmetic",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A calculation quantizes decimal values."
}
-->

# Publish decimal rounding mode for output amounts

**Use when.** A calculation quantizes decimal values.

**Problem.** Boundary results differ between rounding conventions.

**Practice.** Specify the project's rounding mode and output scale.

**Example (illustrative).** A half-way test amount is rounded by the documented policy.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Check positive and negative half-way fixtures.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/decimal.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
