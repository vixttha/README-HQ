<!-- catalog
{
  "title": "Separate exported game access from editor access",
  "summary": "Provide the game launch route independently from opening source in the engine editor.",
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
  "use_when": "A reader may want to play rather than edit the project."
}
-->

# Separate exported game access from editor access

**Use when.** A reader may want to play rather than edit the project.

**Problem.** An editor project may run successfully without establishing that an end user can launch the exported game.

**Practice.** Provide the game launch route independently from opening source in the engine editor.

**Example (illustrative).** A player starts the built executable; a contributor opens the project source.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** A clean player environment launches the stated artifact without installing the editor.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
