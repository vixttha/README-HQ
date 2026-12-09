<!-- catalog
{
  "title": "Document configuration cache invalidation inputs",
  "summary": "Identify important configuration inputs and how to recognize invalidation.",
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
  "use_when": "A build reuses its configured task graph."
}
-->

# Document configuration cache invalidation inputs

**Use when.** A build reuses its configured task graph.

**Problem.** Readers expect reuse after changing inputs that affect configuration.

**Practice.** Identify important configuration inputs and how to recognize invalidation.

**Example (illustrative).** Changing a build property may invalidate cached configuration.

**Limits.** Use the actual Gradle release and enabled cache modes. Configuration-cache reuse does not establish task-output reuse; test the relevant input change and report the distinct outcomes. The example is illustrative, not an executed result.

**Result to check.** Change a documented non-secret input and inspect the next build outcome.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/configuration_cache.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
