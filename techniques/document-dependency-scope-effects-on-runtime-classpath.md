<!-- catalog
{
  "title": "Document dependency scope effects on runtime classpath",
  "summary": "Name the relevant scope and which environment supplies a dependency.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "maven-dependencies",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A Java project declares dependencies with several scopes."
}
-->

# Document dependency scope effects on runtime classpath

**Use when.** A Java project declares dependencies with several scopes.

**Problem.** A build compiles while runtime classes are missing on the intended host.

**Practice.** Name the relevant scope and which environment supplies a dependency.

**Example (illustrative).** A provided server API is available from the deployment container rather than bundled.

**Limits.** Use the actual Maven version, effective POM and resolved tree. Management, scope, mediation and exclusions do not imply that a dependency is present on every classpath. The example is illustrative, not an executed result.

**Result to check.** Inspect packaged contents and run on the stated test host.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
