<!-- catalog
{
  "title": "Map pin aliases to physical connectors",
  "summary": "Show the relationship between software identifier, connector and physical label for the actual board.",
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
  "use_when": "Software pin names differ from physical header markings."
}
-->

# Map pin aliases to physical connectors

**Use when.** Software pin names differ from physical header markings.

**Problem.** Software pin names differ from physical header markings. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Show the relationship between software identifier, connector and physical label for the actual board.

**Example (illustrative).** A sample names both its software pin and the labeled header position.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the sample mapping with the manufacturer's pinout.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
