<!-- catalog
{
  "title": "Document optional transitive dependency consumer action",
  "summary": "Name the optional integration and the direct declaration required when using it.",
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
  "use_when": "A Maven dependency declares an integration optional."
}
-->

# Document optional transitive dependency consumer action

**Use when.** A Maven dependency declares an integration optional.

**Problem.** Consumers assume it propagates automatically to their project.

**Practice.** Name the optional integration and the direct declaration required when using it.

**Example (illustrative).** An application explicitly adds a database adapter used by an optional integration.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Build a minimal consumer with and without the adapter.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
