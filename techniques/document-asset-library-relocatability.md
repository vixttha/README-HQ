<!-- catalog
{
  "title": "Document asset library relocatability",
  "summary": "Describe supported relative path or remapping behavior and the known external requirements.",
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
  "use_when": "A scene's dependencies may use paths tied to one machine."
}
-->

# Document asset library relocatability

**Use when.** A scene's dependencies may use paths tied to one machine.

**Problem.** A scene's dependencies may use paths tied to one machine. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe supported relative path or remapping behavior and the known external requirements.

**Example (illustrative).** A project relocates its supplied asset directory with its scene.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Move a disposable copy and inspect whether the linked resources resolve.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
