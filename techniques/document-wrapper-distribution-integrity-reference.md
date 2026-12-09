<!-- catalog
{
  "title": "Document wrapper distribution integrity reference",
  "summary": "Point to the wrapper properties and checksum when configured.",
  "tasks": [
    "quickstart",
    "verification"
  ],
  "tags": [
    "gradle-build",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project downloads a build tool via its wrapper."
}
-->

# Document wrapper distribution integrity reference

**Use when.** A project downloads a build tool via its wrapper.

**Problem.** Users cannot connect a wrapper upgrade to the downloaded distribution.

**Practice.** Point to the wrapper properties and checksum when configured.

**Example (illustrative).** The distribution URL and SHA-256 are reviewed together during an upgrade.

**Limits.** Use the checked-in wrapper and actual Java/toolchain requirements. Wrapper bootstrap can require a distribution download; successful startup does not establish target Java compatibility. The example is illustrative, not an executed result.

**Result to check.** Compare the configured distribution and its published digest.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
