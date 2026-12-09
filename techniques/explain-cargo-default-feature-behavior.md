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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare the actual enabled feature sets and supported build results.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
