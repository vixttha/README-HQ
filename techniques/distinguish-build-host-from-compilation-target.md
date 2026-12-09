<!-- catalog
{
  "title": "Distinguish build host from compilation target",
  "summary": "Name the host and target independently and identify where tests can execute.",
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
  "use_when": "A project cross-compiles binaries."
}
-->

# Distinguish build host from compilation target

**Use when.** A project cross-compiles binaries.

**Problem.** A successful host build is misrepresented as target execution.

**Practice.** Name the host and target independently and identify where tests can execute.

**Example (illustrative).** An x64 Linux host builds an ARM target; execution occurs on an ARM test device.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the artifact architecture and separate the host and target test results.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
