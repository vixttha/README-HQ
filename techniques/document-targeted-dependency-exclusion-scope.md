<!-- catalog
{
  "title": "Document targeted dependency exclusion scope",
  "summary": "Show the exclusion on its specific parent dependency and inspect other paths separately.",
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
  "use_when": "A dependency declaration excludes a conflicting transitive library."
}
-->

# Document targeted dependency exclusion scope

**Use when.** A dependency declaration excludes a conflicting transitive library.

**Problem.** Readers assume one exclusion removes that artifact from every dependency path.

**Practice.** Show the exclusion on its specific parent dependency and inspect other paths separately.

**Example (illustrative).** One plugin excludes an unwanted logging implementation from its path.

**Limits.** Use the actual Maven version, effective POM and resolved tree. Management, scope, mediation and exclusions do not imply that a dependency is present on every classpath. The example is illustrative, not an executed result.

**Result to check.** Inspect the resolved dependency tree for any remaining paths.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
