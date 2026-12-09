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

**Limits.** Column access and iteration do not establish example-level random access. Streaming may still fetch data or use local storage. The example and proposed check are not target execution evidence.

**Result to check.** Using a tiny fixture, iterate the streamed dataset and compare the supported example-access operations with the materialized dataset.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/stream.mdx#L58-L64). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Streaming creates an IterableDataset; example-level random access is not its interface. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [distinguish dataset cache footprint from source size](distinguish-dataset-cache-footprint-from-source-size.md). Access-interface constraints, rather than cache footprint.
