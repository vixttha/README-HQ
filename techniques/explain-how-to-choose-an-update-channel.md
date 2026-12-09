<!-- catalog
{
  "title": "Explain how to choose an update channel",
  "summary": "When multiple release streams are offered, state the differences in stability, update cadence, and what the reader should install.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "project-scope"
  ],
  "aliases": [
    "release channels"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The project publishes parallel release channels with different update expectations."
}
-->

# Explain how to choose an update channel

**Use when.** The project publishes parallel release channels with different update expectations.

**Reader task.** Purpose and audience.

**Problem.** A reader may install an experimental build when they expected the supported stable release.

**Practice.** When multiple release streams are offered, state the differences in stability, update cadence, and what the reader should install. nginx labels mainline, stable, and legacy downloads.

**Example (illustrative).** Use Stable for normal installs or Preview to try unfinished features with a separate configuration.

**Limits.** Describe actual maintenance and compatibility policy for each channel. Do not promise release cadence or support beyond the published policy.

**Result to check.** A reader can choose a channel and find its update or rollback path.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [nginx release channels](https://nginx.org/en/download.html)
