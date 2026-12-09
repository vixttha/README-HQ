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

**Limits.** Decoding support and object types depend on the library release and feature. Do not assume all media types share the same API. The example and proposed check are not target execution evidence.

**Result to check.** Read one authorized audio fixture with decoding enabled and disabled using the documented supported API; record the returned types without printing private paths.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/audio_load.mdx#L95-L115). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The audio example distinguishes decoded objects from access to paths/bytes with decoding disabled in the documented streaming interface. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [distinguish dataset streaming from materialized loading](distinguish-dataset-streaming-from-materialized-loading.md). Feature representation on access, rather than overall dataset access mode.
