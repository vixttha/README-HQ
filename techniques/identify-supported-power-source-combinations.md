<!-- catalog
{
  "title": "Identify supported power-source combinations",
  "summary": "List supported input arrangements and restrictions from the board manufacturer rather than suggesting arbitrary simultaneous supplies.",
  "tasks": [
    "overview"
  ],
  "tags": [
    "electronics",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A hardware project has several power input options."
}
-->

# Identify supported power-source combinations

**Use when.** A hardware project has several power input options.

**Problem.** A hardware project has several power input options. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** List supported input arrangements and restrictions from the board manufacturer rather than suggesting arbitrary simultaneous supplies.

**Example (illustrative).** The board guide documents its allowed external and USB power arrangements.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Check the selected arrangement against the exact board documentation.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
