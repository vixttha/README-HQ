<!-- catalog
{
  "title": "Document cross build staging versus runtime install paths",
  "summary": "Label host staging and target runtime destinations separately.",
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
  "use_when": "A cross-compilation installs into a staging tree."
}
-->

# Document cross build staging versus runtime install paths

**Use when.** A cross-compilation installs into a staging tree.

**Problem.** Readers mistake the packaging directory for a path on the device.

**Practice.** Label host staging and target runtime destinations separately.

**Example (illustrative).** Stage files under a local package directory for a target /usr installation.

**Limits.** Name both host and target toolchains, architectures and execution environments. Host compilation success cannot substitute for target execution; avoid deploying to real devices without authorization. The example is illustrative, not an executed result.

**Result to check.** Inspect the staged tree and intended deployment paths.

**Evidence.** [Primary research lead](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
