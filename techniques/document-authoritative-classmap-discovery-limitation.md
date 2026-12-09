<!-- catalog
{
  "title": "Document authoritative classmap discovery limitation",
  "summary": "State whether dynamic class discovery is supported and when classmap regeneration is required.",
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
  "use_when": "A deployment enables authoritative classmap loading."
}
-->

# Document authoritative classmap discovery limitation

**Use when.** A deployment enables authoritative classmap loading.

**Problem.** Dynamically added classes may not be discovered by the optimized route.

**Practice.** State whether dynamic class discovery is supported and when classmap regeneration is required.

**Example (illustrative).** A plugin added after deployment requires the documented build step if applicable.

**Limits.** Match Composer configuration and the deployed install mode. Authoritative classmaps and development-only mappings can change available classes; test from a clean consumer installation. The example is illustrative, not an executed result.

**Result to check.** Exercise a disposable class addition using the supported route.

**Evidence.** [Primary research lead](https://getcomposer.org/doc/03-cli.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
