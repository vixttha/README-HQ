<!-- catalog
{
  "title": "Document public compatibility surface before applying semantic versioning",
  "summary": "Define its public API or contract before explaining increments.",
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
  "use_when": "A project adopts semantic versioning."
}
-->

# Document public compatibility surface before applying semantic versioning

**Use when.** A project adopts semantic versioning.

**Problem.** Readers cannot determine which changes count as incompatible.

**Practice.** Define its public API or contract before explaining increments.

**Example (illustrative).** A CLI specifies stable command arguments and output formats.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare version decisions with the documented surface.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
