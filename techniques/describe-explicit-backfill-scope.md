<!-- catalog
{
  "title": "Describe explicit backfill scope",
  "summary": "Document the selected interval range and side-effect expectations.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "airflow-runs",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A pipeline repairs historic partitions."
}
-->

# Describe explicit backfill scope

**Use when.** A pipeline repairs historic partitions.

**Problem.** Operators may unintentionally rerun a broader date range.

**Practice.** Document the selected interval range and side-effect expectations.

**Example (illustrative).** Backfill three test-day partitions only.

**Limits.** Use the actual timetable, time zone, DAG and run configuration. A successful DAG-run status is not necessarily a success for every task or output; test catchup and backfill only on a bounded fixture. The example is illustrative, not an executed result.

**Result to check.** Inspect created runs and resulting partition inventory.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
