<!-- catalog
{
  "title": "Document autoload regeneration after mapping change",
  "summary": "Show the maintained regeneration command and a small class-resolution check.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "composer-autoload",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A PHP project changes its namespace mappings."
}
-->

# Document autoload regeneration after mapping change

**Use when.** A PHP project changes its namespace mappings.

**Problem.** New classes remain unavailable until generated autoload metadata is refreshed.

**Practice.** Show the maintained regeneration command and a small class-resolution check.

**Example (illustrative).** A newly added project namespace requires regenerating the autoloader.

**Limits.** Match Composer configuration and the deployed install mode. Authoritative classmaps and development-only mappings can change available classes; test from a clean consumer installation. The example is illustrative, not an executed result.

**Result to check.** Run regeneration and resolve a fixture class.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/03-cli.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
