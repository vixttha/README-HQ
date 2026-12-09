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

**Limits.** Do not infer uniform global permutation from a small sample or a finite shuffle buffer. The example and proposed check are not target execution evidence.

**Result to check.** Use a fixture larger than its shuffle buffer, record buffer size, seed and shard count, and compare the emitted sequence with the input.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/stream.mdx#L104-L126). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Buffered sampling replaces emitted entries and may also shuffle shard order; epoch changes can alter the seed. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document dataset iteration order assumptions](document-dataset-iteration-order-assumptions.md). Scope of a particular shuffle algorithm, rather than every source of ordering variation.
