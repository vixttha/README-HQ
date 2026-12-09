<!-- catalog
{
  "title": "Document game asset reimport triggers",
  "summary": "Show how import changes become effective.",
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
  "use_when": "An asset has configurable import settings."
}
-->

# Document game asset reimport triggers

**Use when.** An asset has configurable import settings.

**Problem.** A setting change appears ineffective until reimport.

**Practice.** Show how import changes become effective.

**Example (illustrative).** A texture compression change requires reimport.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the imported asset after reimport.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
