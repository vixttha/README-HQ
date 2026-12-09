<!-- catalog
{
  "title": "Publish relationship test null handling",
  "summary": "Document null policy and separate required-value check.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "dbt-tests",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A referential test checks linked records."
}
-->

# Publish relationship test null handling

**Use when.** A referential test checks linked records.

**Problem.** Readers assume null values are also rejected.

**Practice.** Document null policy and separate required-value check.

**Example (illustrative).** A nullable foreign key uses an additional not-null test only when required.

**Limits.** Use the actual adapter and configured severity thresholds. A test's violating rows, warnings and failures must be interpreted separately; test null and boundary cases where applicable. The example is illustrative, not an executed result.

**Result to check.** Test null and orphaned references separately.

**Evidence.** [Primary research lead](https://docs.getdbt.com/docs/build/data-tests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
