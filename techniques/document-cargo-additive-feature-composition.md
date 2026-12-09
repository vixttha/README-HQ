<!-- catalog
{
  "title": "Document Cargo additive feature composition",
  "summary": "Explain that feature selection can combine requested capabilities and identify combinations the crate actually supports.",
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
  "use_when": "Multiple dependencies request crate features."
}
-->

# Document Cargo additive feature composition

**Use when.** Multiple dependencies request crate features.

**Problem.** Multiple dependencies request crate features. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain that feature selection can combine requested capabilities and identify combinations the crate actually supports.

**Example (illustrative).** Two consumers enable different features of the same dependency in a shared build.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the resolved feature graph for the representative configuration.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
