<!-- catalog
{
  "title": "Distinguish prebuild freshness from source freshness",
  "summary": "Explain update triggers and which setup executes after creation.",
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
  "use_when": "Prebuilt dependencies may lag source revisions."
}
-->

# Distinguish prebuild freshness from source freshness

**Use when.** Prebuilt dependencies may lag source revisions.

**Problem.** Readers mistake a cached environment for a frozen checkout.

**Practice.** Explain update triggers and which setup executes after creation.

**Example (illustrative).** A commit triggers a new prebuild while checkout tracks the selected revision.

**Limits.** Check repository entitlement, configured region and branch. Prebuild freshness and availability vary; document the cold-start route rather than promising a prebuilt environment. The example is illustrative, not an executed result.

**Result to check.** Inspect checkout SHA and dependency versions.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/prebuilding-your-codespaces/configuring-prebuilds). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
