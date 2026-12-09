<!-- catalog
{
  "title": "Document test preset association",
  "summary": "Pair the test preset with the matching configure preset and required build step.",
  "tasks": [
    "quickstart",
    "verification"
  ],
  "tags": [
    "cmake-build",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A CMake repository has multiple configured builds."
}
-->

# Document test preset association

**Use when.** A CMake repository has multiple configured builds.

**Problem.** Tests are accidentally executed against a different build directory.

**Practice.** Pair the test preset with the matching configure preset and required build step.

**Example (illustrative).** Run the debug test preset after building debug artifacts.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** Verify CTest reports the expected build and tests.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
