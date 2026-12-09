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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Test null and orphaned references separately.

**Evidence.** [Primary research lead](https://docs.getdbt.com/docs/build/data-tests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
