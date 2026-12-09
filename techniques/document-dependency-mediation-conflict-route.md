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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the dependency tree and selected version.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
