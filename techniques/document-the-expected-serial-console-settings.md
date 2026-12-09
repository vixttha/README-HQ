<!-- catalog
{
  "title": "Document the expected serial console settings",
  "summary": "Name the correct interface, baud setting when applicable, and log output expected from the sample.",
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
  "use_when": "A board reports results over a serial connection."
}
-->

# Document the expected serial console settings

**Use when.** A board reports results over a serial connection.

**Problem.** A mismatch in baud rate or serial settings can make working firmware appear to emit no usable output.

**Practice.** Name the correct interface, baud setting when applicable, and log output expected from the sample.

**Example (illustrative).** The board's documented debug console shows a startup message.

**Limits.** Use the exact supported board revision, peripheral configuration and manufacturer limits. A simulator or successful build does not establish safe physical wiring or device behavior. The illustrative example is not an executed result.

**Result to check.** Connect to the correct disposable test board and identify the expected output.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
