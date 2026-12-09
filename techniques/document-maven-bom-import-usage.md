<!-- catalog
{
  "title": "Document Maven BOM import usage",
  "summary": "Provide the management import example and separate library dependencies.",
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
  "use_when": "A library family publishes a bill of materials for aligned dependencies."
}
-->

# Document Maven BOM import usage

**Use when.** A library family publishes a bill of materials for aligned dependencies.

**Problem.** Readers put the BOM in ordinary runtime dependencies or manually combine incompatible versions.

**Practice.** Provide the management import example and separate library dependencies.

**Example (illustrative).** A consumer imports the platform BOM and declares its selected client module.

**Limits.** Use the actual Maven version, effective POM and resolved tree. Management, scope, mediation and exclusions do not imply that a dependency is present on every classpath. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective POM and resolved versions.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
