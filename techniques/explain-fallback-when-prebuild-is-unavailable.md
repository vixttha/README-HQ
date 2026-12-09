<!-- catalog
{
  "title": "Explain fallback when prebuild is unavailable",
  "summary": "Describe normal creation fallback and progress indicators.",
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
  "use_when": "A workspace can start without its prebuild."
}
-->

# Explain fallback when prebuild is unavailable

**Use when.** A workspace can start without its prebuild.

**Problem.** A slower startup looks like failure.

**Practice.** Describe normal creation fallback and progress indicators.

**Example (illustrative).** A cold workspace installs dependencies from scratch.

**Limits.** Check repository entitlement, configured region and branch. Prebuild freshness and availability vary; document the cold-start route rather than promising a prebuilt environment. The example is illustrative, not an executed result.

**Result to check.** Create without a prebuild and verify readiness.

**Evidence.** [Primary research lead](https://docs.github.com/en/codespaces/prebuilding-your-codespaces/configuring-prebuilds). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
