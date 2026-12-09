<!-- catalog
{
  "title": "Distinguish simulator from physical board outcomes",
  "summary": "State which capabilities are simulated and which require an actual connected device.",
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
  "use_when": "A firmware sample supports simulation and real hardware."
}
-->

# Distinguish simulator from physical board outcomes

**Use when.** A firmware sample supports simulation and real hardware.

**Problem.** A simulated success may omit timing, wiring or peripheral behavior that matters on the actual board.

**Practice.** State which capabilities are simulated and which require an actual connected device.

**Example (illustrative).** A simulated sensor supplies fixture readings rather than a physical measurement.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Compare the documented outcome types without claiming physical execution.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
