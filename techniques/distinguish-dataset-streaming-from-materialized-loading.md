<!-- catalog
{
  "title": "Distinguish dataset streaming from materialized loading",
  "summary": "Describe the supported access mode and the operations or guarantees it changes.",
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
  "use_when": "A dataset is available through iterable or fully materialized access."
}
-->

# Distinguish dataset streaming from materialized loading

**Use when.** A dataset is available through iterable or fully materialized access.

**Problem.** A streaming dataset may not support indexing, full-length calculation or reuse in the same way as materialized data.

**Practice.** Describe the supported access mode and the operations or guarantees it changes.

**Example (illustrative).** A streamed sample can begin before the full dataset is downloaded.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Compare the documented iteration behavior with a materialized fixture.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
