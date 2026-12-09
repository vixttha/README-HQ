<!-- catalog
{
  "title": "Explain premajor stability convention",
  "summary": "State actual compatibility expectations during initial development.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "semver",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product is below version one."
}
-->

# Explain premajor stability convention

**Use when.** A product is below version one.

**Problem.** Readers infer stable guarantees from minor numbers alone.

**Practice.** State actual compatibility expectations during initial development.

**Example (illustrative).** A zero-major API may change between minor releases.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect release policy and migration notes.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
