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

**Problem.** A board accepts power at one voltage and signals at another. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Document actual power inputs and compatible logic domains in separate fields linked to board specifications.

**Example (illustrative).** A board's supply connector and its logic signals have different requirements.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare each field with the exact board's official specifications before connection.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
