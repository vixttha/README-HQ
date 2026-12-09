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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect run metadata and resulting partition.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
