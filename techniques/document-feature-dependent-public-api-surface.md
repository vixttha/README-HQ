<!-- catalog
{
  "title": "Document feature-dependent public API surface",
  "summary": "Mark the feature condition beside the affected public item and link version-matched reference.",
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
  "use_when": "Public symbols are available only under certain build features."
}
-->

# Document feature-dependent public API surface

**Use when.** Public symbols are available only under certain build features.

**Problem.** Public symbols are available only under certain build features. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Mark the feature condition beside the affected public item and link version-matched reference.

**Example (illustrative).** An adapter type is exported only when its named feature is selected.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare public API availability across supported build configurations.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
