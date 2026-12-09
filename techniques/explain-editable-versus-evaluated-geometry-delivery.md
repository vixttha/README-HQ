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

**Problem.** A project distributes both editable scene data and evaluated outputs. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify which artifact preserves procedural controls and which is intended for direct consumption.

**Example (illustrative).** A source scene contains editable geometry nodes while an export contains evaluated mesh data.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect both artifacts and locate the editable controls only in the appropriate source.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
