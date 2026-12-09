<!-- catalog
{
  "title": "Document grounding and reference requirements",
  "summary": "Identify the reference arrangement from the actual circuit and distinguish isolated from nonisolated interfaces.",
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
  "use_when": "A peripheral connection depends on a shared reference or isolation."
}
-->

# Document grounding and reference requirements

**Use when.** A peripheral connection depends on a shared reference or isolation.

**Problem.** A peripheral connection depends on a shared reference or isolation. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the reference arrangement from the actual circuit and distinguish isolated from nonisolated interfaces.

**Example (illustrative).** A supported sensor wiring diagram identifies its reference connection.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the documented circuit against authoritative specifications without improvising wiring.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
