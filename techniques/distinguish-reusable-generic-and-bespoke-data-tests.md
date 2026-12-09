<!-- catalog
{
  "title": "Distinguish reusable generic and bespoke data tests",
  "summary": "Explain generic parameters versus standalone SQL tests.",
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
  "use_when": "A transformation project supports multiple test forms."
}
-->

# Distinguish reusable generic and bespoke data tests

**Use when.** A transformation project supports multiple test forms.

**Problem.** Contributors place specialized assertions in reusable declarations incorrectly.

**Practice.** Explain generic parameters versus standalone SQL tests.

**Example (illustrative).** A reusable not-null test differs from a custom cross-table rule.

**Limits.** Use the actual adapter and configured severity thresholds. A test's violating rows, warnings and failures must be interpreted separately; test null and boundary cases where applicable. The example is illustrative, not an executed result.

**Result to check.** Run both tests against fixture data.

**Evidence.** [Primary research lead](https://docs.getdbt.com/docs/build/data-tests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
