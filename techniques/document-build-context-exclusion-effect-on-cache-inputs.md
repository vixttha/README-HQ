<!-- catalog
{
  "title": "Document build context exclusion effect on cache inputs",
  "summary": "List relevant ignored paths and explain their relation to build input scope.",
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
  "use_when": "A container build excludes unused workspace files."
}
-->

# Document build context exclusion effect on cache inputs

**Use when.** A container build excludes unused workspace files.

**Problem.** Generated files in a build context can waste transfer and invalidate reusable layers.

**Practice.** List relevant ignored paths and explain their relation to build input scope.

**Example (illustrative).** A local test-output directory is excluded.

**Limits.** Match the builder, platform, cache backend and build inputs. Cache reuse is an optimization, not a required runtime dependency; a clean build must succeed without an external cache. The example is illustrative, not an executed result.

**Result to check.** Modify an excluded file and inspect the build context.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source review (2026-12-08).** [Inspected reference](https://docs.docker.com/build/cache/optimize/). Docker recommends small build contexts to avoid unnecessary invalidation. Live reference. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Keep the context small](https://docs.docker.com/build/cache/optimize/#keep-the-context-small). The guide documents excluding irrelevant files from the build context. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
