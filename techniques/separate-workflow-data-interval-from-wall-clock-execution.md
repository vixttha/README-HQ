<!-- catalog
{
  "title": "Separate workflow data interval from wall clock execution",
  "summary": "Document interval start and end independently from actual run time.",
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
  "use_when": "A scheduled pipeline processes time windows."
}
-->

# Separate workflow data interval from wall clock execution

**Use when.** A scheduled pipeline processes time windows.

**Problem.** Readers use execution time as the processed interval.

**Practice.** Document interval start and end independently from actual run time.

**Example (illustrative).** A daily run processes the preceding calendar day.

**Limits.** Use the actual timetable, time zone, DAG and run configuration. A successful DAG-run status is not necessarily a success for every task or output; test catchup and backfill only on a bounded fixture. The example is illustrative, not an executed result.

**Result to check.** Inspect run metadata and resulting partition.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
