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

**Problem.** A scene references external files that may be packed. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify which resources are contained in the blend file and which still require external files.

**Example (illustrative).** A scene packs selected textures but keeps an external library dependency.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Open a disposable copied project with external resources unavailable and inspect missing dependencies.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
