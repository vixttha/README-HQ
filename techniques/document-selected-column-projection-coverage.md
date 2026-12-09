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
  "evidence": "unverified",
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

**Result to check.** Inspect the returned schema and separately check full schema when required.

**Evidence.** [Primary research lead](https://github.com/apache/arrow/blob/main/docs/source/python/parquet/parquet.rst). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
