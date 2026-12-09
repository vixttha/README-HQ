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

**Limits.** Transitive feature activation may depend on other dependency paths. Do not describe a feature implication as a runtime toggle. The example is illustrative, not an executed result.

**Result to check.** Trace the feature declarations in Cargo.toml and inspect `cargo tree -e features` with only the named feature requested. Confirm implied capabilities and distinguish them from runtime settings.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#the-features-section). A named feature can enable other named features or optional dependencies. Live reference; target execution and README adoption remain unverified.
