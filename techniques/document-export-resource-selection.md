<!-- catalog
{
  "title": "Document export resource selection",
  "summary": "Identify the resource inclusion and exclusion configuration and name representative runtime dependencies.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "game-export",
    "research-expansion",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An export includes only selected project resources."
}
-->

# Document export resource selection

**Use when.** An export includes only selected project resources.

**Problem.** An export may omit required assets when its include and exclude rules differ from the editor's project inventory.

**Practice.** Identify the resource inclusion and exclusion configuration and name representative runtime dependencies.

**Example (illustrative).** An export includes the selected scenes and required resources but omits development fixtures.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Inspect the actual exported artifact and exercise an included scene.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
