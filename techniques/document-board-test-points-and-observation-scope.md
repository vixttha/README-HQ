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

**Problem.** A hardware verification references a measurement location. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the documented test point and measurement meaning using the exact schematic, without asking readers to probe unknown circuitry.

**Example (illustrative).** A manufacturer-designated test point is linked to its documented signal.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Verify the identifier and expected measurement against the approved test procedure.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
