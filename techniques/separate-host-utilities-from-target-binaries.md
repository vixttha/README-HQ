<!-- catalog
{
  "title": "Separate host utilities from target binaries",
  "summary": "Identify which utilities are compiled for the host and which files are deployed to the target.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "cmake-cross",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A cross-build generates tools needed during the build."
}
-->

# Separate host utilities from target binaries

**Use when.** A cross-build generates tools needed during the build.

**Problem.** A target executable cannot run on the build host.

**Practice.** Identify which utilities are compiled for the host and which files are deployed to the target.

**Example (illustrative).** A schema compiler runs on the host while the firmware runs on the device.

**Limits.** Name both host and target toolchains, architectures and execution environments. Host compilation success cannot substitute for target execution; avoid deploying to real devices without authorization. The example is illustrative, not an executed result.

**Result to check.** Execute the host utility and inspect the target artifact independently.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
