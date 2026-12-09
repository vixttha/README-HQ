<!-- catalog
{
  "title": "Explain weighted pool slot consumption",
  "summary": "Show slot weight for expensive tasks.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "airflow-pools",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Tasks reserve different numbers of slots."
}
-->

# Explain weighted pool slot consumption

**Use when.** Tasks reserve different numbers of slots.

**Problem.** Readers count tasks instead of capacity units.

**Practice.** Show slot weight for expensive tasks.

**Example (illustrative).** A heavy task consumes two of four slots.

**Limits.** Use the configured pool, slot accounting and actual task states. Deferred task accounting and weighted slots can vary; idle workers do not guarantee capacity in a constrained pool. The example is illustrative, not an executed result.

**Result to check.** Observe occupied capacity in a test DAG.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
