<!-- catalog
{
  "title": "Distinguish original game assets from imported cache",
  "summary": "Identify source files and reproducible imported artifacts.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "godot-import",
    "research-expansion",
    "expansion-v017",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An engine generates derived assets from sources."
}
-->

# Distinguish original game assets from imported cache

**Use when.** An engine generates derived assets from sources.

**Problem.** Contributors edit generated files instead of originals.

**Practice.** Identify source files and reproducible imported artifacts.

**Example (illustrative).** Edit the source texture rather than the generated cache.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Reimport a sample asset and confirm the result.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
