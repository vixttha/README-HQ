<!-- catalog
{
  "title": "Explain asset import setting persistence",
  "summary": "Identify the project-managed import metadata that should be retained.",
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
  "use_when": "Import configuration must survive a fresh checkout."
}
-->

# Explain asset import setting persistence

**Use when.** Import configuration must survive a fresh checkout.

**Problem.** Readers recreate settings manually after cloning.

**Practice.** Identify the project-managed import metadata that should be retained.

**Example (illustrative).** Commit the relevant asset import settings.

**Limits.** Use the matching Godot release, source asset and target import settings. Imported cache files are generated; an editor preview does not prove target export behavior. The example is illustrative, not an executed result.

**Result to check.** Clone into a clean workspace and verify equivalent import.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
