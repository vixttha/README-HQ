<!-- catalog
{
  "title": "Distinguish production and development autoload mappings",
  "summary": "Label which namespaces are available under normal and no-dev installs.",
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
  "use_when": "A PHP project declares development-only namespace mappings."
}
-->

# Distinguish production and development autoload mappings

**Use when.** A PHP project declares development-only namespace mappings.

**Problem.** A production build tries to load test-only code.

**Practice.** Label which namespaces are available under normal and no-dev installs.

**Example (illustrative).** Test fixtures use an autoload-dev namespace not shipped in the production route.

**Limits.** Match Composer configuration and the deployed install mode. Authoritative classmaps and development-only mappings can change available classes; test from a clean consumer installation. The example is illustrative, not an executed result.

**Result to check.** Build both modes and check the intended class loading.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/03-cli.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
