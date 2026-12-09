<!-- catalog
{
  "title": "Differentiate DAG run result from every task result",
  "summary": "Explain terminal-state aggregation and review relevant task states.",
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
  "use_when": "A scheduler summarizes a graph execution."
}
-->

# Differentiate DAG run result from every task result

**Use when.** A scheduler summarizes a graph execution.

**Problem.** Readers assume overall success proves all internal tasks succeeded.

**Practice.** Explain terminal-state aggregation and review relevant task states.

**Example (illustrative).** A permissive final task may mask an earlier failure.

**Limits.** Use the actual timetable, time zone, DAG and run configuration. A successful DAG-run status is not necessarily a success for every task or output; test catchup and backfill only on a bounded fixture. The example is illustrative, not an executed result.

**Result to check.** Inspect task results alongside the run state.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
