<!-- catalog
{
  "title": "Document single versus multi configuration selection",
  "summary": "Name the generator and where Debug or Release is selected.",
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
  "use_when": "A CMake generator may support multiple configurations."
}
-->

# Document single versus multi configuration selection

**Use when.** A CMake generator may support multiple configurations.

**Problem.** Users pass the build type at the wrong stage.

**Practice.** Name the generator and where Debug or Release is selected.

**Example (illustrative).** For a multi-config generator, select Release during the build.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** Inspect the resulting configuration and artifact path.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
