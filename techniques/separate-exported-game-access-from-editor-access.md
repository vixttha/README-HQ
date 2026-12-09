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

**Problem.** A reader may want to play rather than edit the project. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Provide the game launch route independently from opening source in the engine editor.

**Example (illustrative).** A player starts the built executable; a contributor opens the project source.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** A clean player environment launches the stated artifact without installing the editor.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
