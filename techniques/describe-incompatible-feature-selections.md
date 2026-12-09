<!-- catalog
{
  "title": "Describe incompatible feature selections",
  "summary": "Identify unsupported combinations and their actual diagnostic rather than implying any subset works.",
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
  "use_when": "A crate has genuinely conflicting build modes."
}
-->

# Describe incompatible feature selections

**Use when.** A crate has genuinely conflicting build modes.

**Problem.** A crate has genuinely conflicting build modes. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify unsupported combinations and their actual diagnostic rather than implying any subset works.

**Example (illustrative).** Two alternative backend modes cannot both be enabled in the documented build.

**Limits.** Do not call an untested combination incompatible. A negative test must fail for the documented incompatibility, not an unrelated compilation or dependency error. The example is illustrative, not an executed result.

**Result to check.** In a disposable crate fixture, run the supported individual feature configurations, then the declared incompatible combination. Record the actual diagnostic and exit status rather than assuming every combination fails or passes.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#mutually-exclusive-features). Cargo recommends additive features; unavoidable incompatible selections should be detected explicitly. Live reference; target execution and README adoption remain unverified.
