<!-- catalog
{
  "title": "Distinguish prerelease precedence from build metadata",
  "summary": "Explain which identifiers affect version precedence.",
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
  "use_when": "A version includes prerelease and build identifiers."
}
-->

# Distinguish prerelease precedence from build metadata

**Use when.** A version includes prerelease and build identifiers.

**Problem.** Consumers sort versions incorrectly.

**Practice.** Explain which identifiers affect version precedence.

**Example (illustrative).** A release candidate sorts before its final version.

**Limits.** Apply Semantic Versioning only where adopted and identify the precise public contract. Pre-1.0 releases and project-specific commitments differ; do not infer that version labels alone prove compatibility. The example is illustrative, not an executed result.

**Result to check.** Run the project's version comparator on an ordinary release, its prerelease and two equal-precedence versions differing only in build metadata.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clauses 9 through 11 specify precedence and build metadata. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Clauses 9–11](https://semver.org/spec/v2.0.0.html). Pre-release identifiers participate in precedence, build metadata does not. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
