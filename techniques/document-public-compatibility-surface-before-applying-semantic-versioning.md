<!-- catalog
{
  "title": "Document public compatibility surface before applying semantic versioning",
  "summary": "Define its public API or contract before explaining increments.",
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
  "status": "retired",
  "use_when": "A project adopts semantic versioning.",
  "replacement": "declare-public-interface-boundary"
}
-->

# Document public compatibility surface before applying semantic versioning

**Retired duplicate.** Use the [canonical technique](declare-public-interface-boundary.md). This record retains its historical ID and evidence.

**Use when.** A project adopts semantic versioning.

**Problem.** Readers cannot determine which changes count as incompatible.

**Practice.** Define its public API or contract before explaining increments.

**Example (illustrative).** A CLI specifies stable command arguments and output formats.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare version decisions with the documented surface.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
