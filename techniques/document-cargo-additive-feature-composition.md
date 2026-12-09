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

**Limits.** Resolver and target contexts can separate feature sets; do not claim a global union across every dependency context. The example is illustrative, not an executed result.

**Result to check.** Use `cargo tree -e features` to inspect a fixture with two consumers requesting different features. Compare the effective feature set with the project documentation and test the combined configuration.

**Evidence.** [Cargo Book — features](https://doc.rust-lang.org/cargo/reference/features.html#feature-unification). Dependency feature requests may be unified for the same package under the applicable resolver. Live reference; target execution and README adoption remain unverified.
