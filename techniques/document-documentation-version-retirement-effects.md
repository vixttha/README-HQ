<!-- catalog
{
  "title": "Document documentation version retirement effects",
  "summary": "State the archived access route and redirect plan for a removed version if supported.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "docusaurus-versioning",
    "research-expansion",
    "expansion-v016",
    "documentation"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A versioned site removes old versions from its published inventory."
}
-->

# Document documentation version retirement effects

**Use when.** A versioned site removes old versions from its published inventory.

**Problem.** Previously shared URLs may stop resolving even though source history remains.

**Practice.** State the archived access route and redirect plan for a removed version if supported.

**Example (illustrative).** An obsolete guide is retained at a historical source revision after its site version is withdrawn.

**Limits.** Check source and published version routes together. Version snapshots and sidebars may be independent; archive or redirect old URLs before removing public access where intended. The example is illustrative, not an executed result.

**Result to check.** In a disposable versioned-site fixture, inspect `versions.json`, the selected version snapshot and sidebar, and any deployed-version filtering. Build before and after the documented removal in separate copies; verify representative old paths and the retained historical source route.

**Evidence.** [Docusaurus versioning](https://docusaurus.io/docs/versioning/). The guide describes the version inventory and removal procedure; it does not establish redirects or historical access for a particular site. Live reference inspected; target execution and README adoption remain unverified.

**Related technique.** [document published documentation redirect expectations](document-published-documentation-redirect-expectations.md). Version retirement removes or hides a version from the published inventory; redirect handling is a separate URL compatibility policy.
