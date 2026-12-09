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

**Problem.** Unstated calibration inputs can make a sensor's reported values incomparable to the documented measurement.

**Practice.** Name the calibration inputs, unit and supported procedure, linking the relevant hardware reference.

**Example (illustrative).** An ADC sample documents the configured reference and scale used for a fixture.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Inspect the actual configuration and compare a known reference measurement.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
