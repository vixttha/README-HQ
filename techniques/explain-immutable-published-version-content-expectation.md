<!-- catalog
{
  "title": "Explain immutable published version content expectation",
  "summary": "Describe corrected-release practice rather than changing existing version contents.",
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
  "use_when": "A released version identifies distributed content."
}
-->

# Explain immutable published version content expectation

**Use when.** A released version identifies distributed content.

**Problem.** Readers cannot reproduce a version when files are silently replaced.

**Practice.** Describe corrected-release practice rather than changing existing version contents.

**Example (illustrative).** A correction is published under a new version.

**Limits.** Apply Semantic Versioning only where adopted and identify the precise public contract. Pre-1.0 releases and project-specific commitments differ; do not infer that version labels alone prove compatibility. The example is illustrative, not an executed result.

**Result to check.** Compare release identifiers and artifact checksums.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clause 3 specifies released-version immutability. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Clause 3](https://semver.org/spec/v2.0.0.html). Released version contents are immutable under SemVer; release a new version for changes. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
