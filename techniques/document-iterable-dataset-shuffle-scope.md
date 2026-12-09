<!-- catalog
{
  "title": "Document iterable dataset shuffle scope",
  "summary": "Explain the configured shuffle method and distinguish it from a guaranteed global permutation.",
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
  "use_when": "An iterable dataset uses bounded shuffling."
}
-->

# Document iterable dataset shuffle scope

**Use when.** An iterable dataset uses bounded shuffling.

**Problem.** Shuffling a stream with a bounded buffer does not necessarily provide the same ordering as a full-dataset shuffle.

**Practice.** Explain the configured shuffle method and distinguish it from a guaranteed global permutation.

**Example (illustrative).** A stream shuffles within its configured buffer.

**Limits.** Check the dataset revision, split, decoding and cache configuration. Use a small authorized fixture for writes or invalidation; avoid implying that a sampled shard establishes full coverage. The illustrative example is not an executed result.

**Result to check.** Inspect the configured method and sample ordering without claiming full randomization.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
