<!-- catalog
{
  "title": "Document power budget versus peripheral demand",
  "summary": "State relevant supported supply limits and distinguish total demand from connector capability using the exact hardware documentation.",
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
  "use_when": "Attached modules draw power from a board supply."
}
-->

# Document power budget versus peripheral demand

**Use when.** Attached modules draw power from a board supply.

**Problem.** Adding peripherals without accounting for combined current demand can exceed the documented supply capability.

**Practice.** State relevant supported supply limits and distinguish total demand from connector capability using the exact hardware documentation.

**Example (illustrative).** A fixture lists its board and attached module load estimates separately.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Review the sum and applicable manufacturer limits before powering the fixture.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
