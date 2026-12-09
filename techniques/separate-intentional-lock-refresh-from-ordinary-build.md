<!-- catalog
{
  "title": "Separate intentional lock refresh from ordinary build",
  "summary": "Give a dedicated update route and describe the expected lock diff.",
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
  "use_when": "Dependencies are locked to recorded resolutions."
}
-->

# Separate intentional lock refresh from ordinary build

**Use when.** Dependencies are locked to recorded resolutions.

**Problem.** A contributor unintentionally changes resolved versions while building.

**Practice.** Give a dedicated update route and describe the expected lock diff.

**Example (illustrative).** A dependency upgrade regenerates lock state in the same change.

**Limits.** Inspect lock coverage and resolved configurations for the actual build. Refresh locks only during an intentional dependency change; ordinary builds should not silently change the dependency contract. The example is illustrative, not an executed result.

**Result to check.** Check that an ordinary build does not modify the lockfile.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/dependency_locking.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
