<!-- catalog
{
  "title": "Explain packed versus external asset dependencies",
  "summary": "Identify which resources are contained in the blend file and which still require external files.",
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
  "use_when": "A scene references external files that may be packed."
}
-->

# Explain packed versus external asset dependencies

**Use when.** A scene references external files that may be packed.

**Problem.** A project file that appears self-contained may still reference files outside it, causing missing assets on another machine.

**Practice.** Identify which resources are contained in the blend file and which still require external files.

**Example (illustrative).** A scene packs selected textures but keeps an external library dependency.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Open a disposable copied project with external resources unavailable and inspect missing dependencies.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
