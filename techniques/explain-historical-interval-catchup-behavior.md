<!-- catalog
{
  "title": "Explain historical interval catchup behavior",
  "summary": "State catchup configuration and expected interval creation.",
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
  "use_when": "A scheduler is enabled after its start date."
}
-->

# Explain historical interval catchup behavior

**Use when.** A scheduler is enabled after its start date.

**Problem.** Readers expect only a current run or every prior run incorrectly.

**Practice.** State catchup configuration and expected interval creation.

**Example (illustrative).** A test DAG starts with catchup disabled.

**Limits.** Use the actual timetable, time zone, DAG and run configuration. A successful DAG-run status is not necessarily a success for every task or output; test catchup and backfill only on a bounded fixture. The example is illustrative, not an executed result.

**Result to check.** Compare generated run intervals against configuration.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
