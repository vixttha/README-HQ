<!-- catalog
{
  "title": "Document the flashing target selection",
  "summary": "Name the supported target-selection mechanism and confirm which disposable device receives the build.",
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
  "use_when": "A flashing tool can address more than one connected device."
}
-->

# Document the flashing target selection

**Use when.** A flashing tool can address more than one connected device.

**Problem.** A flashing tool can address more than one connected device. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the supported target-selection mechanism and confirm which disposable device receives the build.

**Example (illustrative).** A board-specific identifier selects the intended test device.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect target selection before flashing and confirm the expected firmware on the test board.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
