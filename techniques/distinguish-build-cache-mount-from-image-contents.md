<!-- catalog
{
  "title": "Distinguish build cache mount from image contents",
  "summary": "Explain that cache contents are not automatically runtime artifacts.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification"
  ],
  "tags": [
    "docker-build-cache",
    "research-expansion",
    "expansion-v019",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build uses a persistent package-manager cache."
}
-->

# Distinguish build cache mount from image contents

**Use when.** A build uses a persistent package-manager cache.

**Problem.** A build can succeed with cache-mounted files that are absent from the shipped image.

**Practice.** Explain that cache contents are not automatically runtime artifacts.

**Example (illustrative).** A cache mount accelerates downloads during compilation.

**Limits.** Match the builder, platform, cache backend and build inputs. Cache reuse is an optimization, not a required runtime dependency; a clean build must succeed without an external cache. The example is illustrative, not an executed result.

**Result to check.** Inspect the resulting image independently of the build cache.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://docs.docker.com/reference/dockerfile/). Dockerfile cache-mount reference supports build-time cache scope. Live reference. No target execution is asserted.
