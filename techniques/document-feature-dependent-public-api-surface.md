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

**Limits.** A docs build may enable extra features; it is not proof the default build exposes the same API. The example is illustrative, not an executed result.

**Result to check.** Inspect the cfg attributes for a documented public item. Compile a minimal consumer using the required features and a separate configuration without them; compare the intended API availability and link the matching documentation.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#the-features-section). Conditional compilation can make public items available only in selected feature configurations. Live reference; target execution and README adoption remain unverified.
