<!-- catalog
{
  "title": "Distinguish Parquet row group from complete file",
  "summary": "State whether an example reads one group or the entire file and how row count is checked.",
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
  "use_when": "A columnar file consists of multiple independently readable row groups."
}
-->

# Distinguish Parquet row group from complete file

**Use when.** A columnar file consists of multiple independently readable row groups.

**Problem.** A sample of one row group is mistaken for full coverage.

**Practice.** State whether an example reads one group or the entire file and how row count is checked.

**Example (illustrative).** The inspection example reads group zero; the full load concatenates all groups.

**Limits.** Match the Parquet reader, file schema and selected row groups or fields. Reading a projection or group is a scoped inspection, not evidence of complete dataset validity. The example is illustrative, not an executed result.

**Result to check.** Compare group counts and full fixture row count.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Reading row groups](https://github.com/apache/arrow/blob/5cc4952f2af8b5cdf2fdedf3955426ef809182f2/docs/source/python/parquet/parquet.rst#L215). The guide contrasts complete-table reads with row group access. Observed in pinned source documentation; reader outcome not executed.
