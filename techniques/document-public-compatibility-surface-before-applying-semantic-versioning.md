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

**Limits.** Apply Semantic Versioning only where adopted and identify the precise public contract. Pre-1.0 releases and project-specific commitments differ; do not infer that version labels alone prove compatibility. The example is illustrative, not an executed result.

**Result to check.** Compare version decisions with the documented surface.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
