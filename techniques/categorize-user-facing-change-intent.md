<!-- catalog
{
  "title": "Categorize user facing change intent",
  "summary": "Group changes by meaningful user impact such as fixes and removals.",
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
  "use_when": "A release contains several change types."
}
-->

# Categorize user facing change intent

**Use when.** A release contains several change types.

**Problem.** A raw commit list obscures what users need to know.

**Practice.** Group changes by meaningful user impact such as fixes and removals.

**Example (illustrative).** A removed flag is listed separately from a new feature.

**Limits.** Use the actual project's release policy and tag history. A static changelog is neither an inventory of published assets nor proof that an unreleased change is available. The example is illustrative, not an executed result.

**Result to check.** Find the relevant migration item without reading commits.

**Evidence.** [Primary research lead](https://keepachangelog.com/en/1.1.0/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Types of changes](https://keepachangelog.com/en/1.1.0/). The guide documents user-facing change categories and demonstrates them in its changelog. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
