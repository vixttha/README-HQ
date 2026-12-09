<!-- catalog
{
  "title": "Describe hardware measurement calibration inputs",
  "summary": "Name the calibration inputs, unit and supported procedure, linking the relevant hardware reference.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "embedded",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A peripheral reports values that depend on configuration or calibration."
}
-->

# Describe hardware measurement calibration inputs

**Use when.** A peripheral reports values that depend on configuration or calibration.

**Problem.** A peripheral reports values that depend on configuration or calibration. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the calibration inputs, unit and supported procedure, linking the relevant hardware reference.

**Example (illustrative).** An ADC sample documents the configured reference and scale used for a fixture.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the actual configuration and compare a known reference measurement.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
