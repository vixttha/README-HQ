<!-- catalog
{
  "title": "Document unreleased docs source versus released snapshot",
  "summary": "Map current development sources and version snapshots to their published routes.",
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
  "use_when": "A versioned documentation site has current and frozen source trees."
}
-->

# Document unreleased docs source versus released snapshot

**Use when.** A versioned documentation site has current and frozen source trees.

**Problem.** Contributors fix the wrong version or readers confuse Next with stable.

**Practice.** Map current development sources and version snapshots to their published routes.

**Example (illustrative).** The next API guide lives in current docs while release 1.4 has its own snapshot.

**Limits.** Check source and published version routes together. Version snapshots and sidebars may be independent; archive or redirect old URLs before removing public access where intended. The example is illustrative, not an executed result.

**Result to check.** Inspect the current docs source, an exact frozen version directory, the version inventory and the rendered routes from a disposable site build. Confirm each route uses the intended content and distinguish the current development label from the last published version.

**Evidence.** [Docusaurus versioning](https://docusaurus.io/docs/versioning/). The guide describes current docs, versioned snapshots and version routes. Live source inspected; target execution and README adoption remain unverified.

**Related technique.** [separate unreleased changes from published changelog entries](separate-unreleased-changes-from-published-changelog-entries.md). A versioned documentation source tree and its published route can differ from a release changelog's pending and released entries; verify both independently.
