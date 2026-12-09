<!-- catalog
{
  "title": "Explain premajor stability convention",
  "summary": "State actual compatibility expectations during initial development.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "semver",
    "research-expansion",
    "expansion-v0110",
    "release-management"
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

**Limits.** Apply Semantic Versioning only where adopted and identify the precise public contract. Pre-1.0 releases and project-specific commitments differ; do not infer that version labels alone prove compatibility. The example is illustrative, not an executed result.

**Result to check.** Inspect release policy and migration notes.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clause 4 defines initial-development semantics. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Clause 4](https://semver.org/spec/v2.0.0.html). Major version zero is initial development; any stronger guarantees are explicitly project-specific. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
