<!-- catalog
{
  "title": "Distinguish local and remote game content availability",
  "summary": "Label offline-capable features and network-dependent content.",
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
  "use_when": "Some assets load from disk and others from hosting."
}
-->

# Distinguish local and remote game content availability

**Use when.** Some assets load from disk and others from hosting.

**Problem.** Readers assume offline execution includes every asset.

**Practice.** Label offline-capable features and network-dependent content.

**Example (illustrative).** The tutorial scene is local while an optional pack is remote.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the documented offline scenario and inspect behavior.

**Evidence.** [Primary research lead](https://docs.unity.cn/Packages/com.unity.addressables%402.7/manual/builds-full-build.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
