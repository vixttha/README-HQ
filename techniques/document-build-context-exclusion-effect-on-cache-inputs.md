<!-- catalog
{
  "title": "Document build context exclusion effect on cache inputs",
  "summary": "List relevant ignored paths and explain their relation to build input scope.",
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
  "use_when": "A container build excludes unused workspace files."
}
-->

# Document build context exclusion effect on cache inputs

**Use when.** A container build excludes unused workspace files.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** List relevant ignored paths and explain their relation to build input scope.

**Example (illustrative).** A local test-output directory is excluded.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Modify an excluded file and inspect the build context.

**Evidence.** [Primary research lead](https://docs.docker.com/build/cache/optimize/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
