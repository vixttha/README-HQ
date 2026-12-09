<!-- catalog
{
  "title": "Explain editable versus evaluated geometry delivery",
  "summary": "Identify which artifact preserves procedural controls and which is intended for direct consumption.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "blender-assets",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A project distributes both editable scene data and evaluated outputs."
}
-->

# Explain editable versus evaluated geometry delivery

**Use when.** A project distributes both editable scene data and evaluated outputs.

**Problem.** An evaluated mesh may reproduce a visual result while omitting editable modifiers, procedural sources or rig controls.

**Practice.** Identify which artifact preserves procedural controls and which is intended for direct consumption.

**Example (illustrative).** A source scene contains editable geometry nodes while an export contains evaluated mesh data.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Inspect both artifacts and locate the editable controls only in the appropriate source.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
