<!-- catalog
{
  "title": "Identify dataset shard selection",
  "summary": "Name the shard selection rule and distinguish a partial selection from the complete dataset.",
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
  "use_when": "A dataset is distributed as several shards."
}
-->

# Identify dataset shard selection

**Use when.** A dataset is distributed as several shards.

**Problem.** A shard subset can be mistaken for the complete dataset when its selection and intended coverage are unstated.

**Practice.** Name the shard selection rule and distinguish a partial selection from the complete dataset.

**Example (illustrative).** A first-example command uses a named subset of published shards.

**Limits.** A file glob may change with the source revision. A selected subset is not evidence of complete dataset coverage. The example and proposed check are not target execution evidence.

**Result to check.** Use a local synthetic inventory of named files; resolve the stated selection and check file names and split assignment against it.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/loading.mdx#L40-L66). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The loader accepts data_files/data_dir to select a subset and map files to splits. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document dataset iteration order assumptions](document-dataset-iteration-order-assumptions.md). Which files are included, rather than the order in which records appear.
