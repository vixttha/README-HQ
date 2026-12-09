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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the resolved dependency tree for any remaining paths.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
