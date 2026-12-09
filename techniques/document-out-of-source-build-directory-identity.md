<!-- catalog
{
  "title": "Document out of source build directory identity",
  "summary": "Give each supported configuration its own build directory and name it in subsequent commands.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "cmake-build",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A CMake build supports isolated output directories."
}
-->

# Document out of source build directory identity

**Use when.** A CMake build supports isolated output directories.

**Problem.** Readers mix generated files with source or incompatible caches.

**Practice.** Give each supported configuration its own build directory and name it in subsequent commands.

**Example (illustrative).** Use build/linux-debug and build/linux-release separately.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** Verify generated files are confined to the selected directory.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
