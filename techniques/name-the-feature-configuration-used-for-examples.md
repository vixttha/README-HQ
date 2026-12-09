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

**Limits.** Examples may require other prerequisites or target-specific features. Avoid implying that all examples run under the default configuration. The example is illustrative, not an executed result.

**Result to check.** In a disposable fixture, run the documented `cargo run --example NAME --features FEATURE` invocation, with the actual flags for default selection as needed. Record the expected harmless output and test the advertised default behavior independently.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#command-line-feature-options). Cargo feature-selection flags determine the configuration used for a build or example. Live reference; target execution and README adoption remain unverified.
