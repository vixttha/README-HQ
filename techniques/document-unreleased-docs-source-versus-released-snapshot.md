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

**Result to check.** Inspect both rendered version routes and their source files.

**Evidence.** [Primary research lead](https://docusaurus.io/docs/versioning). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
