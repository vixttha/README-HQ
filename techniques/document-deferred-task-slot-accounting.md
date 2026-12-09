<!-- catalog
{
  "title": "Document deferred task slot accounting",
  "summary": "State whether deferred tasks count in the pool.",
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
  "use_when": "A pool may count deferred tasks differently."
}
-->

# Document deferred task slot accounting

**Use when.** A pool may count deferred tasks differently.

**Problem.** Operators cannot reconcile apparent occupancy.

**Practice.** State whether deferred tasks count in the pool.

**Example (illustrative).** A waiting sensor may release capacity under configured policy.

**Limits.** Use the configured pool, slot accounting and actual task states. Deferred task accounting and weighted slots can vary; idle workers do not guarantee capacity in a constrained pool. The example is illustrative, not an executed result.

**Result to check.** Inspect pool settings and deferred task state.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
