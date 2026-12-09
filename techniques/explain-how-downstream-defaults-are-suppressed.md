<!-- catalog
{
  "title": "Explain how downstream defaults are suppressed",
  "summary": "Describe the supported dependency declaration and what other dependency paths may re-enable.",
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
  "use_when": "A consumer wishes to avoid optional dependency behavior."
}
-->

# Explain how downstream defaults are suppressed

**Use when.** A consumer wishes to avoid optional dependency behavior.

**Problem.** A consumer wishes to avoid optional dependency behavior. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe the supported dependency declaration and what other dependency paths may re-enable.

**Example (illustrative).** A direct dependency disables defaults but another path can still request a feature.

**Limits.** Do not promise default suppression based on one manifest entry; inspect the resolved graph and resolver context. The example is illustrative, not an executed result.

**Result to check.** Construct a disposable consumer with `default-features = false`, inspect the reverse feature graph using `cargo tree -e features -i dependency`, and repeat with a second path that requests defaults. Record the effective result.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#dependency-features). One dependency declaration disabling defaults does not prevent another path from enabling them. Live reference; target execution and README adoption remain unverified.
