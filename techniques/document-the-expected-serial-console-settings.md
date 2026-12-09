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

**Problem.** A board reports results over a serial connection. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the correct interface, baud setting when applicable, and log output expected from the sample.

**Example (illustrative).** The board's documented debug console shows a startup message.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Connect to the correct disposable test board and identify the expected output.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
