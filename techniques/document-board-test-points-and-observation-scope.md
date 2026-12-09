<!-- catalog
{
  "title": "Document board test points and observation scope",
  "summary": "Name the documented test point and measurement meaning using the exact schematic, without asking readers to probe unknown circuitry.",
  "tasks": [
    "overview",
    "verification"
  ],
  "tags": [
    "electronics",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A hardware verification references a measurement location."
}
-->

# Document board test points and observation scope

**Use when.** A hardware verification references a measurement location.

**Problem.** A measurement at an unlabeled test point can be misinterpreted as evidence about a different circuit node.

**Practice.** Name the documented test point and measurement meaning using the exact schematic, without asking readers to probe unknown circuitry.

**Example (illustrative).** A manufacturer-designated test point is linked to its documented signal.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Verify the identifier and expected measurement against the approved test procedure.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
