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

**Limits.** Use the matching Godot release, source asset and target import settings. Imported cache files are generated; an editor preview does not prove target export behavior. The example is illustrative, not an executed result.

**Result to check.** Inspect the imported asset after reimport.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
