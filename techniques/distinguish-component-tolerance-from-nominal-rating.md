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

**Problem.** A parts specification includes tolerance or variation. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Label nominal values separately from tolerated ranges where the design depends on them.

**Example (illustrative).** A design names a nominal resistor value and its required tolerance.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Check the selected component against the design's documented tolerance.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
