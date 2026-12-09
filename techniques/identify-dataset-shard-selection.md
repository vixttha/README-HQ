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

**Problem.** A shard subset can be mistaken for the complete dataset when its selection and intended coverage are unstated.

**Practice.** Name the shard selection rule and distinguish a partial selection from the complete dataset.

**Example (illustrative).** A first-example command uses a named subset of published shards.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Compare the retrieved shard inventory with the documented selection.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
