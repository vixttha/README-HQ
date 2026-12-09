<!-- catalog
{
  "title": "Publish prebuild eligibility conditions",
  "summary": "List eligible branches, configurations and regions.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "codespaces",
    "research-expansion",
    "expansion-v017"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Cloud development environments use prebuilds."
}
-->

# Publish prebuild eligibility conditions

**Use when.** Cloud development environments use prebuilds.

**Problem.** Users expect every branch or region to be prebuilt.

**Practice.** List eligible branches, configurations and regions.

**Example (illustrative).** Only main has a prebuild in the selected region.

**Limits.** Check repository entitlement, configured region and branch. Prebuild freshness and availability vary; document the cold-start route rather than promising a prebuilt environment. The example is illustrative, not an executed result.

**Result to check.** Compare a new workspace with prebuild settings.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/prebuilding-your-codespaces/configuring-prebuilds). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
