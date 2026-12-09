<!-- catalog
{
  "title": "Explain Cargo default-feature behavior",
  "summary": "Name the default feature set and describe supported behavior when default features are disabled.",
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
  "use_when": "A Rust crate enables optional behavior by default."
}
-->

# Explain Cargo default-feature behavior

**Use when.** A Rust crate enables optional behavior by default.

**Problem.** A Rust crate enables optional behavior by default. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the default feature set and describe supported behavior when default features are disabled.

**Example (illustrative).** A minimal build disables default integrations and enables only the needed capability.

**Limits.** Disabling defaults for the root package does not guarantee every dependency default is disabled. The example is illustrative, not an executed result.

**Result to check.** Compare `cargo tree -e features` for a default fixture build and `cargo tree -e features --no-default-features`; run the intended minimal and default behavior checks.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#the-default-feature). The default feature set is enabled unless the relevant invocation or dependency configuration disables it. Live reference; target execution and README adoption remain unverified.
