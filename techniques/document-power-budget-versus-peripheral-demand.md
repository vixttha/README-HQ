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

**Problem.** Attached modules draw power from a board supply. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State relevant supported supply limits and distinguish total demand from connector capability using the exact hardware documentation.

**Example (illustrative).** A fixture lists its board and attached module load estimates separately.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Review the sum and applicable manufacturer limits before powering the fixture.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
