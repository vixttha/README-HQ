<!-- catalog
{
  "title": "Distinguish build cache mount from image contents",
  "summary": "Explain that cache contents are not automatically runtime artifacts.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "docker-build-cache",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build uses a persistent package-manager cache."
}
-->

# Distinguish build cache mount from image contents

**Use when.** A build uses a persistent package-manager cache.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain that cache contents are not automatically runtime artifacts.

**Example (illustrative).** A cache mount accelerates downloads during compilation.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the resulting image independently of the build cache.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
