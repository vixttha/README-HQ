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

**Result to check.** Confirm the configured board identifier and revision against the supported sample, then run a compile-only check before any authorized physical flash.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Board-specific ADC sample](https://github.com/zephyrproject-rtos/zephyr/blob/19bec87e35050ad2c81be43a6d89a5b5cdc332b1/samples/drivers/adc/adc_dt/README.rst#L12-L16). The sample states ADC channels and pins are board-specific; identify the exact target and consult manufacturer documentation. This establishes source context only; the target check has not been executed.

**Related technique.** [separate firmware version from hardware compatibility](separate-firmware-version-from-hardware-compatibility.md). This record verifies the build-target identifier before compilation; the linked OTA specialization evaluates compatibility of an already built firmware image with the board and partition layout.
