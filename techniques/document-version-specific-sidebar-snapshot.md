<!-- catalog
{
  "title": "Document version-specific sidebar snapshot",
  "summary": "Identify the sidebar configuration for each maintained release.",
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
  "use_when": "A documentation version cut copies navigation configuration."
}
-->

# Document version-specific sidebar snapshot

**Use when.** A documentation version cut copies navigation configuration.

**Problem.** A maintainer updates current navigation and expects old version menus to change.

**Practice.** Identify the sidebar configuration for each maintained release.

**Example (illustrative).** A release-specific sidebar is updated only for the affected version.

**Limits.** Check source and published version routes together. Version snapshots and sidebars may be independent; archive or redirect old URLs before removing public access where intended. The example is illustrative, not an executed result.

**Result to check.** Build the site and compare menus for current and historical versions.

**Evidence.** [Primary research lead](https://docusaurus.io/docs/versioning). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
