<!-- catalog
{
  "title": "Document export preset identity",
  "summary": "Name the exact preset and platform target beside the export procedure.",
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
  "use_when": "A game uses named export configurations."
}
-->

# Document export preset identity

**Use when.** A game uses named export configurations.

**Problem.** Selecting the wrong export preset can produce an artifact for a different platform or distribution mode.

**Practice.** Name the exact preset and platform target beside the export procedure.

**Example (illustrative).** A Windows release uses the repository's desktop export preset.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Inspect the selected preset and produced artifact.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
