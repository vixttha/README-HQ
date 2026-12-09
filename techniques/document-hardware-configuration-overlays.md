<!-- catalog
{
  "title": "Document hardware configuration overlays",
  "summary": "Identify the overlay file and which peripheral properties it changes.",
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
  "use_when": "A firmware sample needs board-specific peripheral routing."
}
-->

# Document hardware configuration overlays

**Use when.** A firmware sample needs board-specific peripheral routing.

**Problem.** An overlay selected for a different board can change pin assignments or device configuration without an obvious compilation failure.

**Practice.** Identify the overlay file and which peripheral properties it changes.

**Example (illustrative).** An ADC example supplies a board-specific channel overlay.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Use the exact documented board target and compile a disposable sample; inspect the generated peripheral configuration against the board's authoritative documentation.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Board-specific ADC overlay](https://github.com/zephyrproject-rtos/zephyr/blob/19bec87e35050ad2c81be43a6d89a5b5cdc332b1/samples/drivers/adc/adc_dt/README.rst#L27-L33). The sample links board-specific overlay configuration; it does not establish compatibility with unrelated boards. This establishes source context only; the target check has not been executed.
