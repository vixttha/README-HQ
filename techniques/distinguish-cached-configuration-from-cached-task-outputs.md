<!-- catalog
{
  "title": "Distinguish cached configuration from cached task outputs",
  "summary": "Name the cache reported and what stage it avoids.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "gradle-cache",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build exposes multiple kinds of caching."
}
-->

# Distinguish cached configuration from cached task outputs

**Use when.** A build exposes multiple kinds of caching.

**Problem.** A cache hit is interpreted as evidence that all outputs were reused.

**Practice.** Name the cache reported and what stage it avoids.

**Example (illustrative).** A configuration-cache hit skips configuration but compilation may still execute.

**Limits.** Use the actual Gradle release and enabled cache modes. Configuration-cache reuse does not establish task-output reuse; test the relevant input change and report the distinct outcomes. The example is illustrative, not an executed result.

**Result to check.** Inspect distinct configuration and task outcome messages.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/configuration_cache.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
