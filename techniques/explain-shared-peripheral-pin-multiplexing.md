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

**Problem.** A board shares pins among peripheral functions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the mutually dependent pin assignments and which functions cannot be assumed to operate simultaneously.

**Example (illustrative).** A particular interface assignment occupies pins otherwise used by another peripheral.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare selected functions with the actual pin multiplexing configuration.

**Evidence.** [Primary research lead](https://docs.arduino.cc/tutorials/uno-q/power-specification/). Proposed documentation adaptation, not an independently executed target check.
