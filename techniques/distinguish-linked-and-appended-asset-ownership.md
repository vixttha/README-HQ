<!-- catalog
{
  "title": "Distinguish linked and appended asset ownership",
  "summary": "Explain whether the imported object retains a library link or becomes local editable data.",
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
  "use_when": "A Blender project imports assets from another file."
}
-->

# Distinguish linked and appended asset ownership

**Use when.** A Blender project imports assets from another file.

**Problem.** Users may edit what they believe is a local asset even though it still depends on a linked library.

**Practice.** Explain whether the imported object retains a library link or becomes local editable data.

**Example (illustrative).** A linked asset follows source updates while an appended asset is a local copy.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Modify a disposable source asset and compare the documented import behavior.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
