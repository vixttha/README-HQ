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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Try a supported configuration and the named conflicting fixture configuration.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
