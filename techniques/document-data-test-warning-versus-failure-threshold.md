<!-- catalog
{
  "title": "Document data test warning versus failure threshold",
  "summary": "State configured thresholds and pipeline treatment.",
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
  "use_when": "A test has configurable severity."
}
-->

# Document data test warning versus failure threshold

**Use when.** A test has configurable severity.

**Problem.** Readers interpret warnings as failed release gates.

**Practice.** State configured thresholds and pipeline treatment.

**Example (illustrative).** One anomaly warns while a larger count fails.

**Limits.** Use the actual adapter and configured severity thresholds. A test's violating rows, warnings and failures must be interpreted separately; test null and boundary cases where applicable. The example is illustrative, not an executed result.

**Result to check.** Generate boundary fixtures and inspect outcomes.

**Evidence.** [Primary research lead](https://docs.getdbt.com/docs/build/data-tests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
