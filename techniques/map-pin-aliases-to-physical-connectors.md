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

**Problem.** A software pin alias may not match the physical header number, causing an incorrectly wired connection.

**Practice.** Show the relationship between software identifier, connector and physical label for the actual board.

**Example (illustrative).** A sample names both its software pin and the labeled header position.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Compare the sample mapping with the manufacturer's pinout.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
