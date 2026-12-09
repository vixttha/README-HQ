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

**Problem.** Firmware examples require a particular board variant. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the build target identifier and relevant board revision beside the build command.

**Example (illustrative).** A multi-core board uses the selected core's target rather than its marketing name.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the target with the supported build configuration.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
