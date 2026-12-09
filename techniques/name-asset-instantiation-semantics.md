<!-- catalog
{
  "title": "Name asset instantiation semantics",
  "summary": "Describe which import operation creates the intended relationship and what editing affects.",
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
  "use_when": "A scene can use a reusable asset as an instance or local object."
}
-->

# Name asset instantiation semantics

**Use when.** A scene can use a reusable asset as an instance or local object.

**Problem.** Instancing a collection or object can preserve shared references where a user expects independent editable copies.

**Practice.** Describe which import operation creates the intended relationship and what editing affects.

**Example (illustrative).** A collection instance references its source collection rather than duplicating every object.

**Limits.** Use the Blender release and asset type actually supported by the project. For portable handoff, inspect external links and open a disposable copy on another workspace; a thumbnail is not proof of editability. The illustrative example is not an executed result.

**Result to check.** Inspect a disposable scene and compare source and instance changes.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
