<!-- catalog
{
  "title": "Name the feature configuration used for examples",
  "summary": "State the actual feature selection next to the example and avoid suggesting that a default build supports it.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A crate example requires a nondefault feature."
}
-->

# Name the feature configuration used for examples

**Use when.** A crate example requires a nondefault feature.

**Problem.** A crate example requires a nondefault feature. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State the actual feature selection next to the example and avoid suggesting that a default build supports it.

**Example (illustrative).** A serialization example requires the declared serialization feature.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Execute the example in the stated feature configuration.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
