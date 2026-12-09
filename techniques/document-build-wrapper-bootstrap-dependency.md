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

**Limits.** Use the checked-in wrapper and actual Java/toolchain requirements. Wrapper bootstrap can require a distribution download; successful startup does not establish target Java compatibility. The example is illustrative, not an executed result.

**Result to check.** Run the wrapper in a clean environment without global Gradle.

**Evidence.** [Primary research lead](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
