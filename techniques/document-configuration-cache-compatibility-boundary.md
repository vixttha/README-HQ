<!-- catalog
{
  "title": "Document configuration cache compatibility boundary",
  "summary": "State which tasks support the cache and give a normal uncached route.",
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
  "use_when": "A project has tasks that cannot use a configuration cache."
}
-->

# Document configuration cache compatibility boundary

**Use when.** A project has tasks that cannot use a configuration cache.

**Problem.** Users interpret a cache compatibility error as a build failure for every mode.

**Practice.** State which tasks support the cache and give a normal uncached route.

**Example (illustrative).** The release task is documented as uncached until its plugin supports the feature.

**Limits.** Use the actual Gradle release and enabled cache modes. Configuration-cache reuse does not establish task-output reuse; test the relevant input change and report the distinct outcomes. The example is illustrative, not an executed result.

**Result to check.** Run the supported route and inspect the cache report for the excluded task.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/configuration_cache.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
