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

**Problem.** Assuming independently available power sources can always be combined ignores the board's actual supported power paths.

**Practice.** List supported input arrangements and restrictions from the board manufacturer rather than suggesting arbitrary simultaneous supplies.

**Example (illustrative).** The board guide documents its allowed external and USB power arrangements.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Check the selected arrangement against the exact board documentation.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
