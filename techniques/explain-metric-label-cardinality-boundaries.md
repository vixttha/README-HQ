<!-- catalog
{
  "title": "Explain metric label cardinality boundaries",
  "summary": "Name bounded label dimensions and identify unsupported high-cardinality identifiers.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "metrics",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A metric has labels whose value space affects resource usage."
}
-->

# Explain metric label cardinality boundaries

**Use when.** A metric has labels whose value space affects resource usage.

**Problem.** Unbounded label values such as request IDs can create excessive time-series counts and make metrics unusable.

**Practice.** Name bounded label dimensions and identify unsupported high-cardinality identifiers.

**Example (illustrative).** Use an operation category as a label rather than a unique request identifier.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Inspect a representative metric series set and its configured label dimensions.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
