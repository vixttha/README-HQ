<!-- catalog
{
  "title": "Distinguish simulated Composer platform from actual interpreter",
  "summary": "Describe the modeled target and the separate real platform check.",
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
  "use_when": "A Composer configuration models a deployment platform."
}
-->

# Distinguish simulated Composer platform from actual interpreter

**Use when.** A Composer configuration models a deployment platform.

**Problem.** Dependency resolution may succeed even though the executing interpreter differs.

**Practice.** Describe the modeled target and the separate real platform check.

**Example (illustrative).** A development solver targets the production PHP version while CI checks actual extension availability.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare the modeled platform and the real runtime requirements.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/articles/composer-platform-dependencies.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
