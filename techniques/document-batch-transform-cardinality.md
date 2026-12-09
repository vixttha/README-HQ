<!-- catalog
{
  "title": "Document batch transform cardinality",
  "summary": "Explain whether a transform preserves, expands or filters row count and how output fields stay aligned.",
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
  "use_when": "A data transformation consumes and emits batches."
}
-->

# Document batch transform cardinality

**Use when.** A data transformation consumes and emits batches.

**Problem.** A batch transform can change the number of output records, breaking assumptions about one-to-one labels or counts.

**Practice.** Explain whether a transform preserves, expands or filters row count and how output fields stay aligned.

**Example (illustrative).** A chunking transform emits multiple segments per original example.

**Limits.** A valid equal-length batch does not prove labels remain meaningful; check the transformation's intended correspondence. The example and proposed check are not target execution evidence.

**Result to check.** Map a synthetic three-row batch into six rows, remove or expand retained columns as required, and check output lengths and label alignment.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/about_map_batch.mdx#L16-L29). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Output batches can differ in size from input batches; every returned field in one batch must have the same number of elements. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document dataset transform cache identity](document-dataset-transform-cache-identity.md). Output row and field alignment, rather than cache reuse.
