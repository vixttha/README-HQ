<!-- catalog
{
  "title": "Document feature implication relationships",
  "summary": "Show the actual dependency or implication relationship and distinguish it from independent runtime selection.",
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
  "use_when": "One named build feature activates other features."
}
-->

# Document feature implication relationships

**Use when.** One named build feature activates other features.

**Problem.** One named build feature activates other features. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show the actual dependency or implication relationship and distinguish it from independent runtime selection.

**Example (illustrative).** An integration feature also enables its required protocol support.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare the documented relationship with the manifest and resolved features.

**Evidence.** [Primary research lead](https://doc.rust-lang.org/cargo/reference/features.html). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
