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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare versions using the intended parser.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://semver.org/spec/v2.0.0.html). SemVer 2.0.0 clauses 9 through 11 specify precedence and build metadata. No target execution is asserted.
