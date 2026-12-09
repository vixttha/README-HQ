<!-- catalog
{
  "title": "Distinguish decimal numeric equality from representation significance",
  "summary": "Explain where significant scale matters in the application.",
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
  "use_when": "Equivalent decimal values can retain different exponents."
}
-->

# Distinguish decimal numeric equality from representation significance

**Use when.** Equivalent decimal values can retain different exponents.

**Problem.** Consumers lose intentionally represented trailing zeros.

**Practice.** Explain where significant scale matters in the application.

**Example (illustrative).** Amounts 1.0 and 1.00 compare equally but retain representation differences.

**Limits.** Match the project's precision, rounding and input representation. Decimal arithmetic is not by itself an accounting or financial correctness guarantee; test positive, negative and boundary values. The example is illustrative, not an executed result.

**Result to check.** Check comparison and formatting separately.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/decimal.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
