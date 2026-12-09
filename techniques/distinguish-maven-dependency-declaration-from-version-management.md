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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the effective dependency tree.

**Evidence.** [Primary research lead](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
