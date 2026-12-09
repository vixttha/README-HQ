<!-- catalog
{
  "title": "Pair configure and build preset identities",
  "summary": "Show the configure preset and corresponding build preset as a pair.",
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
  "use_when": "A CMake project ships multiple preset kinds."
}
-->

# Pair configure and build preset identities

**Use when.** A CMake project ships multiple preset kinds.

**Problem.** Readers configure one directory then build a different configuration.

**Practice.** Show the configure preset and corresponding build preset as a pair.

**Example (illustrative).** Configure with dev-linux and build with its matching dev-linux-build preset.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** Confirm the build operates in the directory selected by configuration.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
