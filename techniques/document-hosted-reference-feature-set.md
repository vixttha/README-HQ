<!-- catalog
{
  "title": "Document hosted reference feature set",
  "summary": "State the feature configuration used to produce the reference and connect examples to required features.",
  "tasks": [
    "navigation"
  ],
  "tags": [
    "rustdoc-hosting",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A generated Rust reference enables features beyond ordinary consumers' defaults."
}
-->

# Document hosted reference feature set

**Use when.** A generated Rust reference enables features beyond ordinary consumers' defaults.

**Problem.** Readers expect every documented API after a minimal dependency install.

**Practice.** State the feature configuration used to produce the reference and connect examples to required features.

**Example (illustrative).** An optional integration appears in the hosted all-features reference.

**Limits.** Match crate version, target and features used by the hosted documentation. A generated reference can expose APIs unavailable under default consumer features; compile the actual example. The example is illustrative, not an executed result.

**Result to check.** Inspect build metadata and compile the documented example with its feature set.

**Evidence.** [Primary research lead](https://docs.rs/about/metadata). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
