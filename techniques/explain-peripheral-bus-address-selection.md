<!-- catalog
{
  "title": "Explain peripheral bus address selection",
  "summary": "State how the configured address or chip select maps to the actual module and link its authoritative specifications.",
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
  "use_when": "A board uses peripherals with configurable bus addresses."
}
-->

# Explain peripheral bus address selection

**Use when.** A board uses peripherals with configurable bus addresses.

**Problem.** An incorrect bus address can make a working peripheral appear absent or address an unintended device.

**Practice.** State how the configured address or chip select maps to the actual module and link its authoritative specifications.

**Example (illustrative).** Two otherwise identical sensor modules use different supported addresses.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Compare the configured address with the physical test fixture.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
