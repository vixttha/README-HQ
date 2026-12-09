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

**Problem.** A board uses peripherals with configurable bus addresses. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State how the configured address or chip select maps to the actual module and link its authoritative specifications.

**Example (illustrative).** Two otherwise identical sensor modules use different supported addresses.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the configured address with the physical test fixture.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
