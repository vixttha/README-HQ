<!-- catalog
{
  "title": "Name the exact embedded board target",
  "summary": "State the build target identifier and relevant board revision beside the build command.",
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
  "use_when": "Firmware examples require a particular board variant."
}
-->

# Name the exact embedded board target

**Use when.** Firmware examples require a particular board variant.

**Problem.** A build for a similarly named board may compile but use the wrong processor, pin mapping or memory configuration.

**Practice.** State the build target identifier and relevant board revision beside the build command.

**Example (illustrative).** A multi-core board uses the selected core's target rather than its marketing name.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Compare the target with the supported build configuration.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
