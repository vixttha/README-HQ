<!-- catalog
{
  "title": "Differentiate player build from addressable content build",
  "summary": "Document both build outputs and their relationship.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "unity-addressables",
    "research-expansion",
    "expansion-v017",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A game distributes addressable content separately."
}
-->

# Differentiate player build from addressable content build

**Use when.** A game distributes addressable content separately.

**Problem.** A player build may reference missing content artifacts.

**Practice.** Document both build outputs and their relationship.

**Example (illustrative).** Build the test content catalog before packaging the player.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Load a test address from the packaged player.

**Evidence.** [Primary research lead](https://docs.unity.cn/Packages/com.unity.addressables%402.7/manual/builds-full-build.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
