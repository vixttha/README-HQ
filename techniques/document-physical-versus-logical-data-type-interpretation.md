<!-- catalog
{
  "title": "Document physical versus logical data type interpretation",
  "summary": "Show the logical field type alongside any relevant physical representation.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "parquet-files",
    "research-expansion",
    "expansion-v015",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A columnar format stores physical types with logical annotations."
}
-->

# Document physical versus logical data type interpretation

**Use when.** A columnar format stores physical types with logical annotations.

**Problem.** Readers infer the business meaning from the underlying storage primitive.

**Practice.** Show the logical field type alongside any relevant physical representation.

**Example (illustrative).** A stored integer represents a date through a logical annotation.

**Limits.** Match the Parquet reader, file schema and selected row groups or fields. Reading a projection or group is a scoped inspection, not evidence of complete dataset validity. The example is illustrative, not an executed result.

**Result to check.** Inspect schema metadata and confirm the decoded fixture value.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
