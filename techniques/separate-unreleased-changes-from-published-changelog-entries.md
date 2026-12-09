<!-- catalog
{
  "title": "Separate unreleased changes from published changelog entries",
  "summary": "Keep pending changes in an explicitly unreleased section.",
  "tasks": [
    "handoff",
    "navigation"
  ],
  "tags": [
    "changelog",
    "research-expansion",
    "expansion-v0110",
    "release-management"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A changelog is maintained during development."
}
-->

# Separate unreleased changes from published changelog entries

**Use when.** A changelog is maintained during development.

**Problem.** Users mistake upcoming features for released features.

**Practice.** Keep pending changes in an explicitly unreleased section.

**Example (illustrative).** A planned enhancement is not listed under the last release.

**Limits.** Use the actual project's release policy and tag history. A static changelog is neither an inventory of published assets nor proof that an unreleased change is available. The example is illustrative, not an executed result.

**Result to check.** Compare release notes with the unreleased section.

**Evidence.** [Primary research lead](https://keepachangelog.com/en/1.1.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [How can I reduce the effort required to maintain a changelog?](https://keepachangelog.com/en/1.1.0/). The guide explicitly separates pending changes from released entries. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
