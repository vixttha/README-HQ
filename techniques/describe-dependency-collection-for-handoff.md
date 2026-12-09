<!-- catalog
{
  "title": "Describe dependency collection for handoff",
  "summary": "Provide a project-specific inventory of external assets and the authorized route to obtain them.",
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
  "use_when": "A scene must be shared with all required referenced files."
}
-->

# Describe dependency collection for handoff

**Use when.** A scene must be shared with all required referenced files.

**Problem.** A handed-off project may open with missing textures or linked libraries when its external dependencies are not inventoried.

**Practice.** Provide a project-specific inventory of external assets and the authorized route to obtain them.

**Example (illustrative).** A handoff includes scene, textures and named library references.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Open the handoff in a clean environment and report unresolved dependencies.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
