<!-- catalog
{
  "title": "Document headless export applicability",
  "summary": "Name the actual noninteractive export route and its requirements separately from interactive game rendering.",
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
  "use_when": "A game engine supports an export without an editor window."
}
-->

# Document headless export applicability

**Use when.** A game engine supports an export without an editor window.

**Problem.** A game engine supports an export without an editor window. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual noninteractive export route and its requirements separately from interactive game rendering.

**Example (illustrative).** CI produces an export without displaying a window.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Run the documented export and identify the artifact, without claiming a live play test.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
