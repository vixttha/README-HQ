<!-- catalog
{
  "title": "Distinguish dataset cache footprint from source size",
  "summary": "Describe measured or documented storage components separately from the downloaded source bytes.",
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
  "use_when": "Preparing a dataset may create additional local files."
}
-->

# Distinguish dataset cache footprint from source size

**Use when.** Preparing a dataset may create additional local files.

**Problem.** A compressed download size can seriously understate temporary, decoded and cached storage requirements.

**Practice.** Describe measured or documented storage components separately from the downloaded source bytes.

**Example (illustrative).** A processed cache occupies storage in addition to its input archive.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Measure a disposable small dataset preparation without generalizing to all datasets.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
