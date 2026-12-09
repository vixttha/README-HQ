<!-- catalog
{
  "title": "Document dependency layer ordering for build caching",
  "summary": "Explain which changes invalidate dependency installation.",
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
  "use_when": "A container build restores dependencies before copying sources."
}
-->

# Document dependency layer ordering for build caching

**Use when.** A container build restores dependencies before copying sources.

**Problem.** Copying changing sources before dependency installation can invalidate dependency layers on routine edits.

**Practice.** Explain which changes invalidate dependency installation.

**Example (illustrative).** The dependency manifest is copied before ordinary application files.

**Limits.** Match the builder, platform, cache backend and build inputs. Cache reuse is an optimization, not a required runtime dependency; a clean build must succeed without an external cache. The example is illustrative, not an executed result.

**Result to check.** Change a source file and inspect cache reuse.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://docs.docker.com/build/cache/optimize/). Docker describes ordering stable dependency inputs ahead of changing sources. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Order your layers](https://docs.docker.com/build/cache/optimize/#order-your-layers). The guide demonstrates keeping stable dependency steps before often-changing sources. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
