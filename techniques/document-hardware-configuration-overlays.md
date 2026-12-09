<!-- catalog
{
  "title": "Document hardware configuration overlays",
  "summary": "Identify the overlay file and which peripheral properties it changes.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "embedded",
    "research-expansion",
    "hardware"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A firmware sample needs board-specific peripheral routing."
}
-->

# Document hardware configuration overlays

**Use when.** A firmware sample needs board-specific peripheral routing.

**Problem.** A firmware sample needs board-specific peripheral routing. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify the overlay file and which peripheral properties it changes.

**Example (illustrative).** An ADC example supplies a board-specific channel overlay.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the effective devicetree for the intended channel.

**Evidence.** [Primary research lead](https://docs.zephyrproject.org/latest/samples/drivers/adc/adc_dt/README.html). Proposed documentation adaptation, not an independently executed target check.
