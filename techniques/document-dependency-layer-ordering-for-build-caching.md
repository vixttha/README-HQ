<!-- catalog
{
  "title": "Document dependency layer ordering for build caching",
  "summary": "Explain which changes invalidate dependency installation.",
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
  "use_when": "A container build restores dependencies before copying sources."
}
-->

# Document dependency layer ordering for build caching

**Use when.** A container build restores dependencies before copying sources.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain which changes invalidate dependency installation.

**Example (illustrative).** The dependency manifest is copied before ordinary application files.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Change a source file and inspect cache reuse.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
