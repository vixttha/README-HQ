<!-- catalog
{
  "title": "Separate shared presets from private build overrides",
  "summary": "Point to the shared preset and the local override file separately.",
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
  "use_when": "A CMake project has developer-specific paths."
}
-->

# Separate shared presets from private build overrides

**Use when.** A CMake project has developer-specific paths.

**Problem.** Users commit machine-local settings into the shared preset.

**Practice.** Point to the shared preset and the local override file separately.

**Example (illustrative).** Keep a local SDK path in CMakeUserPresets.json.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** Inspect version control status after applying the local example.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
