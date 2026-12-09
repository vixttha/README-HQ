<!-- catalog
{
  "title": "Document feature test matrix boundaries",
  "summary": "Name configurations actually tested and separate unsupported or untested combinations.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "rust-packaging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A crate tests selected feature configurations rather than every subset."
}
-->

# Document feature test matrix boundaries

**Use when.** A crate tests selected feature configurations rather than every subset.

**Problem.** A crate tests selected feature configurations rather than every subset. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name configurations actually tested and separate unsupported or untested combinations.

**Example (illustrative).** CI covers default, minimal and a supported full configuration.

**Limits.** An all-features build does not demonstrate every subset is supported. Keep skipped, incompatible and untested combinations separate. The example is illustrative, not an executed result.

**Result to check.** Enumerate actual CI configurations, including default, no-default and selected feature combinations as applicable. Run the documented targeted fixture checks and record exact arguments and results for each configuration.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#feature-unification). Feature combinations can differ, and Cargo does not test all possible subsets automatically. Live reference; target execution and README adoption remain unverified.
