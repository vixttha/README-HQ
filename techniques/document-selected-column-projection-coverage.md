<!-- catalog
{
  "title": "Document selected-column projection coverage",
  "summary": "List projected fields and label the example's validation scope.",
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
  "evidence": "observed",
  "status": "active",
  "use_when": "A columnar data reader selects a subset of fields."
}
-->

# Document selected-column projection coverage

**Use when.** A columnar data reader selects a subset of fields.

**Problem.** A successful example does not establish that omitted columns are readable.

**Practice.** List projected fields and label the example's validation scope.

**Example (illustrative).** A quick inspection reads only timestamp and category columns.

**Limits.** Match the Parquet reader, file schema and selected row groups or fields. Reading a projection or group is a scoped inspection, not evidence of complete dataset validity. The example is illustrative, not an executed result.

**Result to check.** Write a small synthetic Parquet fixture with two fields, read one projected column and inspect the schema; do not treat the omitted column as checked.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Reading selected columns](https://github.com/apache/arrow/blob/5cc4952f2af8b5cdf2fdedf3955426ef809182f2/docs/source/python/parquet/parquet.rst#L61-L62). The guide explicitly documents projected reads; projection does not validate omitted columns. Observed in pinned source documentation; reader outcome not executed.
