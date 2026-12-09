<!-- catalog
{
  "title": "Explain immutable published version content expectation",
  "summary": "Describe corrected-release practice rather than changing existing version contents.",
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
  "use_when": "A released version identifies distributed content."
}
-->

# Explain immutable published version content expectation

**Use when.** A released version identifies distributed content.

**Problem.** Readers cannot reproduce a version when files are silently replaced.

**Practice.** Describe corrected-release practice rather than changing existing version contents.

**Example (illustrative).** A correction is published under a new version.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare release identifiers and artifact checksums.

**Evidence.** [Primary research lead](https://semver.org/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
