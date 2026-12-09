<!-- catalog
{
  "title": "Document wrapper distribution flavor selection",
  "summary": "Explain which distribution flavor the project chooses and whether sources are needed.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "gradle-build",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A wrapper can use a binary-only or documentation-inclusive distribution."
}
-->

# Document wrapper distribution flavor selection

**Use when.** A wrapper can use a binary-only or documentation-inclusive distribution.

**Problem.** Readers download a larger distribution without knowing why.

**Practice.** Explain which distribution flavor the project chooses and whether sources are needed.

**Example (illustrative).** CI uses the binary distribution; developers can inspect sources separately.

**Limits.** Use the checked-in wrapper and actual Java/toolchain requirements. Wrapper bootstrap can require a distribution download; successful startup does not establish target Java compatibility. The example is illustrative, not an executed result.

**Result to check.** Check the configured distribution filename.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
