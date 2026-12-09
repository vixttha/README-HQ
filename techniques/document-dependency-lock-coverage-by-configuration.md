<!-- catalog
{
  "title": "Document dependency lock coverage by configuration",
  "summary": "List the configurations covered by locks and the deliberate exclusions.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "gradle-dependencies",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Dependency locking is enabled selectively."
}
-->

# Document dependency lock coverage by configuration

**Use when.** Dependency locking is enabled selectively.

**Problem.** Readers assume all configurations are reproducible from a lockfile.

**Practice.** List the configurations covered by locks and the deliberate exclusions.

**Example (illustrative).** Runtime dependencies are locked while an experimental tool configuration is not.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare resolved configurations against committed lock state.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/dependency_locking.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
