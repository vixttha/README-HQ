<!-- catalog
{
  "title": "Document dataset iteration order assumptions",
  "summary": "State what ordering is provided by the selected source and whether transformations may change it.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "dataset-processing",
    "research-expansion",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A downstream example depends on sequence ordering."
}
-->

# Document dataset iteration order assumptions

**Use when.** A downstream example depends on sequence ordering.

**Problem.** A downstream example depends on sequence ordering. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State what ordering is provided by the selected source and whether transformations may change it.

**Example (illustrative).** A fixture reads shards in their documented order before any shuffle step.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the emitted order for a small controlled dataset.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
