<!-- catalog
{
  "title": "Document consolidated dataset metadata identity",
  "summary": "Label summary metadata separately from the data files and describe its scope.",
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
  "use_when": "A multi-file dataset provides metadata summaries."
}
-->

# Document consolidated dataset metadata identity

**Use when.** A multi-file dataset provides metadata summaries.

**Problem.** Readers mistake a metadata file for a full data file.

**Practice.** Label summary metadata separately from the data files and describe its scope.

**Example (illustrative).** A metadata file describes schema and row group locations across the fixture dataset.

**Limits.** Use the exact dataset root, partition scheme and reader configuration. Summary metadata and path-derived fields do not replace underlying data files or establish full coverage. The example is illustrative, not an executed result.

**Result to check.** Inspect metadata and confirm the underlying files remain necessary.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet_datasets.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
