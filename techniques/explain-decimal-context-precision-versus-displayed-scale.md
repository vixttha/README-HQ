<!-- catalog
{
  "title": "Explain decimal context precision versus displayed scale",
  "summary": "State calculation context and final display quantization separately.",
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
  "use_when": "Arithmetic precision and formatting scale differ."
}
-->

# Explain decimal context precision versus displayed scale

**Use when.** Arithmetic precision and formatting scale differ.

**Problem.** Readers infer internal precision from rendered digits.

**Practice.** State calculation context and final display quantization separately.

**Example (illustrative).** Intermediate results retain more precision than the displayed total.

**Limits.** Match the project's precision, rounding and input representation. Decimal arithmetic is not by itself an accounting or financial correctness guarantee; test positive, negative and boundary values. The example is illustrative, not an executed result.

**Result to check.** Compare intermediate and final fixture values.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/decimal.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
