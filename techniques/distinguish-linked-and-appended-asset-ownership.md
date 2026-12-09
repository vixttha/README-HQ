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

**Problem.** A Blender project imports assets from another file. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain whether the imported object retains a library link or becomes local editable data.

**Example (illustrative).** A linked asset follows source updates while an appended asset is a local copy.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Modify a disposable source asset and compare the documented import behavior.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
