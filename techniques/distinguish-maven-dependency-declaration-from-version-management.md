<!-- catalog
{
  "title": "Distinguish Maven dependency declaration from version management",
  "summary": "Show the separate dependency declaration that activates a managed version.",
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
  "use_when": "A project centralizes dependency versions in dependencyManagement."
}
-->

# Distinguish Maven dependency declaration from version management

**Use when.** A project centralizes dependency versions in dependencyManagement.

**Problem.** Consumers assume managed entries automatically add libraries to their application.

**Practice.** Show the separate dependency declaration that activates a managed version.

**Example (illustrative).** An imported management entry controls a version but the consumer still declares the library.

**Limits.** Use the actual Maven version, effective POM and resolved tree. Management, scope, mediation and exclusions do not imply that a dependency is present on every classpath. The example is illustrative, not an executed result.

**Result to check.** Inspect the effective dependency tree.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
