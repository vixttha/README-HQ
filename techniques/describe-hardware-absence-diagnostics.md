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

**Problem.** A required sensor or peripheral may be absent even though the firmware boots, causing misleading startup success.

**Practice.** Identify the expected missing-device diagnostic and distinguish optional from required devices.

**Example (illustrative).** A test fixture without its optional sensor produces a warning rather than a valid sensor reading.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Compare the disconnected fixture's actual diagnostic with the documented condition.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
