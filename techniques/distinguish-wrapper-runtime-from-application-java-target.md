<!-- catalog
{
  "title": "Distinguish wrapper runtime from application java target",
  "summary": "Name the JVM needed to start Gradle separately from the application target.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "gradle-build",
    "research-expansion",
    "expansion-v014"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A build wrapper and application use different JVM requirements."
}
-->

# Distinguish wrapper runtime from application java target

**Use when.** A build wrapper and application use different JVM requirements.

**Problem.** Readers install only the target JVM and cannot start the build.

**Practice.** Name the JVM needed to start Gradle separately from the application target.

**Example (illustrative).** Gradle starts with JDK 21 while the application is compiled for Java 17.

**Limits.** Use the checked-in wrapper and actual Java/toolchain requirements. Wrapper bootstrap can require a distribution download; successful startup does not establish target Java compatibility. The example is illustrative, not an executed result.

**Result to check.** Run the wrapper version check and inspect the produced target compatibility.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
