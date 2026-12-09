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

**Problem.** An editor operation may require a display or other capability unavailable to a headless export runner.

**Practice.** Name the actual noninteractive export route and its requirements separately from interactive game rendering.

**Example (illustrative).** CI produces an export without displaying a window.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Run the documented export and identify the artifact, without claiming a live play test.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
