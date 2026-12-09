<!-- catalog
{
  "title": "Publish content catalog compatibility boundary",
  "summary": "State the supported relationship between player and content versions.",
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
  "use_when": "Content updates depend on a compatible player and catalog."
}
-->

# Publish content catalog compatibility boundary

**Use when.** Content updates depend on a compatible player and catalog.

**Problem.** Readers mix unrelated builds.

**Practice.** State the supported relationship between player and content versions.

**Example (illustrative).** A catalog is paired with its originating test player.

**Limits.** Use the actual Unity and Addressables package versions and matching player/content profiles. A local editor run does not prove remote catalog compatibility or packaged offline availability. The example is illustrative, not an executed result.

**Result to check.** Verify loading using the documented pair.

**Evidence.** [Primary research lead](https://docs.unity.cn/Packages/com.unity.addressables%402.7/manual/builds-full-build.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
