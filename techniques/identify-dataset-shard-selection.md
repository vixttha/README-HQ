<!-- catalog
{
  "title": "Identify dataset shard selection",
  "summary": "Name the shard selection rule and distinguish a partial selection from the complete dataset.",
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
  "use_when": "A dataset is distributed as several shards."
}
-->

# Identify dataset shard selection

**Use when.** A dataset is distributed as several shards.

**Problem.** A dataset is distributed as several shards. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the shard selection rule and distinguish a partial selection from the complete dataset.

**Example (illustrative).** A first-example command uses a named subset of published shards.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the retrieved shard inventory with the documented selection.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
