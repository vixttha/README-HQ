<!-- catalog
{
  "title": "Document decimal construction from textual amounts",
  "summary": "Show the supported input representation for exact decimal values.",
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
  "use_when": "A system handles decimal precision."
}
-->

# Document decimal construction from textual amounts

**Use when.** A system handles decimal precision.

**Problem.** Readers introduce binary floating-point artifacts before decimal conversion.

**Practice.** Show the supported input representation for exact decimal values.

**Example (illustrative).** An amount is constructed from the string 0.10.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare stored decimal value with the intended amount.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/decimal.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
