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

**Problem.** Moving an asset library can break linked paths when its relocation and remapping assumptions are undocumented.

**Practice.** Describe supported relative path or remapping behavior and the known external requirements.

**Example (illustrative).** A project relocates its supplied asset directory with its scene.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Move a disposable copy and inspect whether the linked resources resolve.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
