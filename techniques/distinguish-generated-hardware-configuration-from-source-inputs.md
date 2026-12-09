<!-- catalog
{
  "title": "Distinguish generated hardware configuration from source inputs",
  "summary": "Link the authored configuration and name the generated output readers can inspect.",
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
  "use_when": "A build emits resolved hardware descriptions."
}
-->

# Distinguish generated hardware configuration from source inputs

**Use when.** A build emits resolved hardware descriptions.

**Problem.** Editing generated configuration instead of its source can create a fix that disappears on the next build.

**Practice.** Link the authored configuration and name the generated output readers can inspect.

**Example (illustrative).** An overlay is authored; the merged device description is a build result.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Build a supported sample without flashing hardware; compare the selected source overlay with the generated devicetree and confirm the expected property.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Inspect generated devicetree](https://github.com/zephyrproject-rtos/zephyr/blob/19bec87e35050ad2c81be43a6d89a5b5cdc332b1/doc/build/dts/howtos.rst#L22). The guide identifies the generated zephyr.dts in the build directory; source inputs and generated output differ. This establishes source context only; the target check has not been executed.
