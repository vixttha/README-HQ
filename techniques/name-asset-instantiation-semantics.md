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

**Problem.** A scene can use a reusable asset as an instance or local object. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe which import operation creates the intended relationship and what editing affects.

**Example (illustrative).** A collection instance references its source collection rather than duplicating every object.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a disposable scene and compare source and instance changes.

**Evidence.** [Primary research lead](https://docs.blender.org/manual/en/5.4/editors/asset_browser.html). Proposed documentation adaptation, not an independently executed target check.
