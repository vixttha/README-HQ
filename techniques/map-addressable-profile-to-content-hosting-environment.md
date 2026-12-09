<!-- catalog
{
  "title": "Map addressable profile to content hosting environment",
  "summary": "Identify profile, resolved paths and environment.",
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
  "use_when": "Content build and load paths depend on profiles."
}
-->

# Map addressable profile to content hosting environment

**Use when.** Content build and load paths depend on profiles.

**Problem.** A test build points to production hosting unexpectedly.

**Practice.** Identify profile, resolved paths and environment.

**Example (illustrative).** The staging profile resolves to staging content hosting.

**Limits.** Use the actual Unity and Addressables package versions and matching player/content profiles. A local editor run does not prove remote catalog compatibility or packaged offline availability. The example is illustrative, not an executed result.

**Result to check.** Inspect resolved catalog references.

**Evidence.** [Primary research lead](https://docs.unity.cn/Packages/com.unity.addressables%402.7/manual/builds-full-build.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
