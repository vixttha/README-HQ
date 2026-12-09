<!-- catalog
{
  "title": "Describe external build cache portability boundary",
  "summary": "Identify cache source, compatibility and fallback when unavailable.",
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
  "use_when": "CI imports or exports build caches."
}
-->

# Describe external build cache portability boundary

**Use when.** CI imports or exports build caches.

**Problem.** A cold runner cannot restore a cache built with an incompatible backend; relying on the cache as an input can break a clean build.

**Practice.** Identify cache source, compatibility and fallback when unavailable.

**Example (illustrative).** A fresh runner imports the designated shared cache.

**Limits.** Match the builder, platform, cache backend and build inputs. Cache reuse is an optimization, not a required runtime dependency; a clean build must succeed without an external cache. The example is illustrative, not an executed result.

**Result to check.** Build once with the cache and once without it.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://docs.docker.com/build/cache/backends/). Docker's cache backend guide describes supported backends and prerequisites. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Cache storage backends](https://docs.docker.com/build/cache/backends/). External caches depend on backend and builder support; a clean build must not require a cache hit. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
