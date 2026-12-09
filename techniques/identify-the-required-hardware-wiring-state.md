<!-- catalog
{
  "title": "Identify the required hardware wiring state",
  "summary": "List the board-specific wiring diagram and required peripheral connection before building or flashing.",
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
  "use_when": "A firmware sample depends on a particular physical connection."
}
-->

# Identify the required hardware wiring state

**Use when.** A firmware sample depends on a particular physical connection.

**Problem.** A firmware sample depends on a particular physical connection. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** List the board-specific wiring diagram and required peripheral connection before building or flashing.

**Example (illustrative).** A sensor sample names the compatible bus and connection diagram.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the wiring against the documented board and peripheral before powering.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
