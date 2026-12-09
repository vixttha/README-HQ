<!-- catalog
{
  "title": "Separate board power input from signal voltage",
  "summary": "Document actual power inputs and compatible logic domains in separate fields linked to board specifications.",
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
  "use_when": "A board accepts power at one voltage and signals at another."
}
-->

# Separate board power input from signal voltage

**Use when.** A board accepts power at one voltage and signals at another.

**Problem.** A board supply voltage does not establish the voltage tolerated by its signal pins.

**Practice.** Document actual power inputs and compatible logic domains in separate fields linked to board specifications.

**Example (illustrative).** A board's supply connector and its logic signals have different requirements.

**Limits.** Confirm manufacturer specifications and the exact hardware revision before using a wiring or measurement example. Do not infer electrical limits from connector shape or software names; use qualified review for unsafe or uncertain circuits. The illustrative example is not an executed result.

**Result to check.** Compare each field with the exact board's official specifications before connection.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
