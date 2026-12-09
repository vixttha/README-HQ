<!-- catalog
{
  "title": "Document dependency mediation conflict route",
  "summary": "Show how to inspect the selected version and why an explicit management entry is needed when applicable.",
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
  "use_when": "Different transitive dependencies request different versions of a library."
}
-->

# Document dependency mediation conflict route

**Use when.** Different transitive dependencies request different versions of a library.

**Problem.** Readers assume all versions are simultaneously installed or the latest always wins.

**Practice.** Show how to inspect the selected version and why an explicit management entry is needed when applicable.

**Example (illustrative).** A test application resolves two dependency paths to one version.

**Limits.** Use the actual Maven version, effective POM and resolved tree. Management, scope, mediation and exclusions do not imply that a dependency is present on every classpath. The example is illustrative, not an executed result.

**Result to check.** Inspect the dependency tree and selected version.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
