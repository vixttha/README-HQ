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

**Problem.** A pipeline that relies on record order may produce different results if the data source or worker configuration changes iteration order.

**Practice.** State what ordering is provided by the selected source and whether transformations may change it.

**Example (illustrative).** A fixture reads shards in their documented order before any shuffle step.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Inspect the emitted order for a small controlled dataset.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
