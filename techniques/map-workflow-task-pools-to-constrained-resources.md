<!-- catalog
{
  "title": "Map workflow task pools to constrained resources",
  "summary": "Document pool assignment and protected resource.",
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
  "use_when": "A scheduler limits groups of tasks."
}
-->

# Map workflow task pools to constrained resources

**Use when.** A scheduler limits groups of tasks.

**Problem.** Readers cannot explain why jobs wait despite idle workers.

**Practice.** Document pool assignment and protected resource.

**Example (illustrative).** Database tasks share a limited pool.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect waiting tasks and pool occupancy.

**Evidence.** [Primary research lead](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
