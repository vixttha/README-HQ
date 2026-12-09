<!-- catalog
{
  "title": "Document cross compilation toolchain selection",
  "summary": "Link the target toolchain file and show how it is selected on initial configuration.",
  "tasks": [
    "verification",
    "quickstart"
  ],
  "tags": [
    "cmake-cross",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Several compilers can build the same source for different targets."
}
-->

# Document cross compilation toolchain selection

**Use when.** Several compilers can build the same source for different targets.

**Problem.** Users accidentally select the host compiler.

**Practice.** Link the target toolchain file and show how it is selected on initial configuration.

**Example (illustrative).** The ARM configuration points to its toolchain file before compiler detection.

**Limits.** Name both host and target toolchains, architectures and execution environments. Host compilation success cannot substitute for target execution; avoid deploying to real devices without authorization. The example is illustrative, not an executed result.

**Result to check.** Inspect the configured compiler and target system.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
