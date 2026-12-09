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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect pool settings and deferred task state.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
