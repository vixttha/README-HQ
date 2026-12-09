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

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the final dependency feature graph rather than only one manifest entry.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
