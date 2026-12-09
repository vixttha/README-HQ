<!-- catalog
{
  "title": "Identify platform specific asset import assumptions",
  "summary": "State relevant target settings and supported platform differences.",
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
  "use_when": "Game assets have target-specific processing settings."
}
-->

# Identify platform specific asset import assumptions

**Use when.** Game assets have target-specific processing settings.

**Problem.** Desktop previews misrepresent another target.

**Practice.** State relevant target settings and supported platform differences.

**Example (illustrative).** A test texture uses target-appropriate compression.

**Limits.** Use the matching Godot release, source asset and target import settings. Imported cache files are generated; an editor preview does not prove target export behavior. The example is illustrative, not an executed result.

**Result to check.** Inspect a target build rather than only the editor.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
