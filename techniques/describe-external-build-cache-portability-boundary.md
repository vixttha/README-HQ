<!-- catalog
{
  "title": "Describe external build cache portability boundary",
  "summary": "Identify cache source, compatibility and fallback when unavailable.",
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
  "use_when": "CI imports or exports build caches."
}
-->

# Describe external build cache portability boundary

**Use when.** CI imports or exports build caches.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Identify cache source, compatibility and fallback when unavailable.

**Example (illustrative).** A fresh runner imports the designated shared cache.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Build once with the cache and once without it.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
