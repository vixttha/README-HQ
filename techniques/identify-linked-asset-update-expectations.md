<!-- catalog
{
  "title": "Identify linked asset update expectations",
  "summary": "Explain when linked updates become visible and how local copies differ.",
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
  "use_when": "External asset changes may affect dependent scenes."
}
-->

# Identify linked asset update expectations

**Use when.** External asset changes may affect dependent scenes.

**Problem.** A linked asset can change when its source library updates; consumers need to know whether changes propagate.

**Practice.** Explain when linked updates become visible and how local copies differ.

**Example (illustrative).** A source library revision changes a linked fixture after reload.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Test the documented reload behavior in a disposable linked scene.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
