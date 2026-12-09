<!-- catalog
{
  "title": "Document hosted API reference target selection",
  "summary": "Name the default documentation target and show how to choose another supported target.",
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
  "use_when": "A Rust crate publishes references for several compilation targets."
}
-->

# Document hosted API reference target selection

**Use when.** A Rust crate publishes references for several compilation targets.

**Problem.** Readers assume the landing page describes their platform-specific interface.

**Practice.** Name the default documentation target and show how to choose another supported target.

**Example (illustrative).** A Linux default reference has a separate Windows target view.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Open the target-specific pages and inspect conditional APIs.

**Evidence.** [Primary research lead](https://docs.rs/about/metadata). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
