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

**Limits.** A prefix comparison is not a full permutation proof or a guarantee of cross-version ordering. The example and proposed check are not target execution evidence.

**Result to check.** Record the first several stable fixture IDs for a fixed seed, epoch and worker count, then vary one setting and compare order.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/stream.mdx#L92-L133). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Shard assignment, shuffle and epoch configuration affect the emitted sequence. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document iterable dataset shuffle scope](document-iterable-dataset-shuffle-scope.md). Overall ordering contract, including workers and epochs, rather than buffer mechanics alone.
