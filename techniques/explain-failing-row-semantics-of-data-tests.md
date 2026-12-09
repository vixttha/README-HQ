<!-- catalog
{
  "title": "Explain failing row semantics of data tests",
  "summary": "Describe that returned rows identify violating records.",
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
  "use_when": "A query-based data test returns exceptions."
}
-->

# Explain failing row semantics of data tests

**Use when.** A query-based data test returns exceptions.

**Problem.** Readers expect the query to return successful rows.

**Practice.** Describe that returned rows identify violating records.

**Example (illustrative).** A uniqueness test returns duplicate keys.

**Limits.** Use the actual adapter and configured severity thresholds. A test's violating rows, warnings and failures must be interpreted separately; test null and boundary cases where applicable. The example is illustrative, not an executed result.

**Result to check.** Insert a duplicate fixture and inspect failure rows.

**Evidence.** [Primary research lead](https://docs.getdbt.com/docs/build/data-tests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
