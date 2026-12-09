<!-- catalog
{
  "title": "Document asset library registration",
  "summary": "Name the library directory and supported registration route separately from opening a scene file.",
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
  "use_when": "Reusable assets appear only in configured libraries."
}
-->

# Document asset library registration

**Use when.** Reusable assets appear only in configured libraries.

**Problem.** Opening a scene does not necessarily register its directory as an asset library, so the asset browser may show nothing.

**Practice.** Name the library directory and supported registration route separately from opening a scene file.

**Example (illustrative).** An asset collection is registered from its supplied directory.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Open the configured asset browser and locate the actual fixture asset.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
