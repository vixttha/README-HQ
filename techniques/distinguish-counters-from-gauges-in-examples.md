<!-- catalog
{
  "title": "Distinguish counters from gauges in examples",
  "summary": "State whether each named metric accumulates events or represents a current value.",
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
  "use_when": "A monitoring guide exposes values with different accumulation semantics."
}
-->

# Distinguish counters from gauges in examples

**Use when.** A monitoring guide exposes values with different accumulation semantics.

**Problem.** Treating a cumulative counter as a current value or a gauge as a monotonically increasing count misstates system behavior.

**Practice.** State whether each named metric accumulates events or represents a current value.

**Example (illustrative).** A request total increases while a queue-length gauge can decrease.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Observe both fixture metrics across controlled operations.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
