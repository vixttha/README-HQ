<!-- catalog
{
  "title": "Distinguish component tolerance from nominal rating",
  "summary": "Label nominal values separately from tolerated ranges where the design depends on them.",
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
  "use_when": "A parts specification includes tolerance or variation."
}
-->

# Distinguish component tolerance from nominal rating

**Use when.** A parts specification includes tolerance or variation.

**Problem.** Using a nominal component rating as an exact or guaranteed operating value can misrepresent the supported electrical range.

**Practice.** Label nominal values separately from tolerated ranges where the design depends on them.

**Example (illustrative).** A design names a nominal resistor value and its required tolerance.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Check the selected component against the design's documented tolerance.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
