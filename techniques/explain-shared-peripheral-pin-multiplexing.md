<!-- catalog
{
  "title": "Explain shared peripheral pin multiplexing",
  "summary": "Name the mutually dependent pin assignments and which functions cannot be assumed to operate simultaneously.",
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
  "use_when": "A board shares pins among peripheral functions."
}
-->

# Explain shared peripheral pin multiplexing

**Use when.** A board shares pins among peripheral functions.

**Problem.** Assigning two functions to one multiplexed pin can cause one peripheral to stop working when the other is enabled.

**Practice.** Name the mutually dependent pin assignments and which functions cannot be assumed to operate simultaneously.

**Example (illustrative).** A particular interface assignment occupies pins otherwise used by another peripheral.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Compare selected functions with the actual pin multiplexing configuration.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
