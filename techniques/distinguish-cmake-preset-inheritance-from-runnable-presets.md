<!-- catalog
{
  "title": "Distinguish CMake preset inheritance from runnable presets",
  "summary": "List only runnable presets as commands and describe hidden bases as maintainer details.",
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
  "use_when": "A shared configuration uses hidden base presets."
}
-->

# Distinguish CMake preset inheritance from runnable presets

**Use when.** A shared configuration uses hidden base presets.

**Problem.** Readers attempt to invoke a base that is not selectable.

**Practice.** List only runnable presets as commands and describe hidden bases as maintainer details.

**Example (illustrative).** Use linux-release rather than its hidden compiler base.

**Limits.** Use the actual CMake release, generator and preset configuration. Single- and multi-configuration generators differ; preserve source and use separate build directories for conflicting configurations. The example is illustrative, not an executed result.

**Result to check.** List presets with the tool and compare the README's runnable entries.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
