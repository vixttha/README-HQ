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

**Problem.** An incompatible ground or reference arrangement can yield invalid signal measurements or unsafe connections.

**Practice.** Identify the reference arrangement from the actual circuit and distinguish isolated from nonisolated interfaces.

**Example (illustrative).** A supported sensor wiring diagram identifies its reference connection.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Inspect the documented circuit against authoritative specifications without improvising wiring.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
