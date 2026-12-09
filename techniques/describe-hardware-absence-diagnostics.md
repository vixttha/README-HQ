<!-- catalog
{
  "title": "Describe hardware absence diagnostics",
  "summary": "Identify the expected missing-device diagnostic and distinguish optional from required devices.",
  "tasks": [
    "quickstart",
    "verification"
  ],
  "tags": [
    "embedded",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A sample may continue or fail when a peripheral is absent."
}
-->

# Describe hardware absence diagnostics

**Use when.** A sample may continue or fail when a peripheral is absent.

**Problem.** A sample may continue or fail when a peripheral is absent. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the expected missing-device diagnostic and distinguish optional from required devices.

**Example (illustrative).** A test fixture without its optional sensor produces a warning rather than a valid sensor reading.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the disconnected fixture's actual diagnostic with the documented condition.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
