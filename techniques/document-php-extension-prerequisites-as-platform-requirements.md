<!-- catalog
{
  "title": "Document PHP extension prerequisites as platform requirements",
  "summary": "List required extensions with the supported PHP version and the route for checking them.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "composer-platform",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A PHP package depends on runtime extensions."
}
-->

# Document PHP extension prerequisites as platform requirements

**Use when.** A PHP package depends on runtime extensions.

**Problem.** Installing PHP alone does not satisfy the application dependency contract.

**Practice.** List required extensions with the supported PHP version and the route for checking them.

**Example (illustrative).** The fixture requires the mbstring extension in addition to PHP.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the platform requirement check in the intended runtime.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/articles/composer-platform-dependencies.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
