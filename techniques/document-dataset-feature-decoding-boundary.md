<!-- catalog
{
  "title": "Document dataset feature decoding boundary",
  "summary": "Explain which values are stored and which are materialized by the reader library.",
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
  "use_when": "A dataset stores raw values and may decode them on access."
}
-->

# Document dataset feature decoding boundary

**Use when.** A dataset stores raw values and may decode them on access.

**Problem.** Decoding a feature may change its type, representation or dependencies, so readers cannot assume the stored value matches the loaded object.

**Practice.** Explain which values are stored and which are materialized by the reader library.

**Example (illustrative).** An audio record has a stored reference and a decoded sample representation.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Inspect raw metadata and the decoded fixture result separately.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
