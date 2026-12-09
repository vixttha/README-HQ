<!-- catalog
{
  "title": "Document build wrapper bootstrap dependency",
  "summary": "Show the wrapper invocation and initial distribution retrieval requirement.",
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
  "use_when": "A project ships Gradle wrapper scripts."
}
-->

# Document build wrapper bootstrap dependency

**Use when.** A project ships Gradle wrapper scripts.

**Problem.** Readers assume a global Gradle installation is required or that bootstrap is offline.

**Practice.** Show the wrapper invocation and initial distribution retrieval requirement.

**Example (illustrative).** Use ./gradlew tasks after the first distribution download.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the wrapper in a clean environment without global Gradle.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
