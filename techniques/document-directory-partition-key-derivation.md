<!-- catalog
{
  "title": "Document directory partition key derivation",
  "summary": "Show dataset-root reading and how partition keys are derived from the directory structure.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "parquet-datasets",
    "research-expansion",
    "expansion-v015",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A dataset encodes some columns in folder paths."
}
-->

# Document directory partition key derivation

**Use when.** A dataset encodes some columns in folder paths.

**Problem.** Readers expect those columns to be stored in every individual file.

**Practice.** Show dataset-root reading and how partition keys are derived from the directory structure.

**Example (illustrative).** A year=2026 directory contributes a year partition column when loaded as a dataset.

**Limits.** Use the exact dataset root, partition scheme and reader configuration. Summary metadata and path-derived fields do not replace underlying data files or establish full coverage. The example is illustrative, not an executed result.

**Result to check.** Compare reading the dataset root and an individual file.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet_datasets.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Partitioned datasets](https://github.com/apache/arrow/blob/5cc4952f2af8b5cdf2fdedf3955426ef809182f2/docs/source/python/parquet/parquet_datasets.rst#L22-L29). The guide documents nested directory partition layouts; inspect actual partition discovery. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
